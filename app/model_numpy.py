# Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com
# Website: https://rakibhasanrimon.wordpress.com/
# Private educational licence - see LICENSE. Do not remove this credit.
"""NumPy inference for Auraltyx AI 100M (int8 weights, KV cache).
Original code written for this package. Only dependency: NumPy (BSD licence)."""
import json, os
import numpy as np

def _ln(x, w, b, eps=1e-5):
    mu = x.mean(-1, keepdims=True)
    var = x.var(-1, keepdims=True)
    return (x - mu) / np.sqrt(var + eps) * w + b

def _silu(x):
    return x / (1.0 + np.exp(-x))

class NumpyModel:
    def __init__(self, model_dir):
        self.cfg = json.load(open(os.path.join(model_dir, "config.json")))
        data = np.load(os.path.join(model_dir, "weights.npz"))
        self.w = {}
        for k in data.files:
            if k.endswith("__q"):
                name = k[:-3]
                q = data[k].astype(np.float32)
                scale = data[name + "__s"].astype(np.float32)
                if q.ndim == 3:      # experts: (E, out, in), scale (E, out)
                    self.w[name] = q * scale[:, :, None]
                else:                # matrix: (out, in), scale (out,)
                    self.w[name] = q * scale[:, None]
            elif not k.endswith("__s"):
                self.w[k] = data[k].astype(np.float32)
        self.d = self.cfg["d"]; self.h = self.cfg["heads"]
        self.dh = self.d // self.h; self.layers = self.cfg["layers"]
        self.experts = self.cfg["experts"]; self.topk = self.cfg["topk"]

    def _moe(self, h, li):
        """h: (T, d) -> (T, d)"""
        router = self.w[f"blocks.{li}.router.weight"]
        logits = h @ router.T
        logits = logits - logits.max(-1, keepdims=True)
        probs = np.exp(logits); probs /= probs.sum(-1, keepdims=True)
        topi = np.argsort(-probs, axis=-1)[:, :self.topk]
        out = np.zeros_like(h)
        gate, up, down = (self.w[f"blocks.{li}.gate"], self.w[f"blocks.{li}.up"],
                          self.w[f"blocks.{li}.down"])
        for t in range(h.shape[0]):
            idx = topi[t]
            wts = probs[t, idx]; wts = wts / wts.sum()
            acc = np.zeros(self.d, dtype=np.float32)
            for j, e in enumerate(idx):
                hidden = _silu(gate[e] @ h[t]) * (up[e] @ h[t])
                acc += wts[j] * (down[e] @ hidden)
            out[t] = acc
        return out

    def prefill(self, ids):
        """Process prompt tokens, return (logits, kv cache list)."""
        T = len(ids)
        x = self.w["emb.weight"][ids] + self.w["pos.weight"][:T]
        kv = []
        for li in range(self.layers):
            h = _ln(x, self.w[f"blocks.{li}.ln1.weight"], self.w[f"blocks.{li}.ln1.bias"])
            qkv = h @ self.w[f"blocks.{li}.qkv.weight"].T
            q, k, v = qkv[:, :self.d], qkv[:, self.d:2*self.d], qkv[:, 2*self.d:]
            q = q.reshape(T, self.h, self.dh).transpose(1, 0, 2)
            k = k.reshape(T, self.h, self.dh).transpose(1, 0, 2)
            v = v.reshape(T, self.h, self.dh).transpose(1, 0, 2)
            kv.append([k, v])
            att = q @ k.transpose(0, 2, 1) / np.sqrt(self.dh)
            mask = np.triu(np.ones((T, T), dtype=bool), 1)
            att[:, mask] = -1e30
            att = np.exp(att - att.max(-1, keepdims=True))
            att /= att.sum(-1, keepdims=True)
            y = (att @ v).transpose(1, 0, 2).reshape(T, self.d)
            x = x + y @ self.w[f"blocks.{li}.proj.weight"].T
            h = _ln(x, self.w[f"blocks.{li}.ln2.weight"], self.w[f"blocks.{li}.ln2.bias"])
            x = x + self._moe(h, li)
        logits = _ln(x[-1], self.w["lnf.weight"], self.w["lnf.bias"]) @ self.w["emb.weight"].T
        return logits, kv

    def step(self, token_id, pos, kv):
        x = self.w["emb.weight"][token_id] + self.w["pos.weight"][pos]
        for li in range(self.layers):
            h = _ln(x, self.w[f"blocks.{li}.ln1.weight"], self.w[f"blocks.{li}.ln1.bias"])
            qkv = self.w[f"blocks.{li}.qkv.weight"] @ h
            q, k, v = qkv[:self.d], qkv[self.d:2*self.d], qkv[2*self.d:]
            q = q.reshape(self.h, self.dh)
            k = k.reshape(self.h, 1, self.dh); v = v.reshape(self.h, 1, self.dh)
            kv[li][0] = np.concatenate([kv[li][0], k], axis=1)
            kv[li][1] = np.concatenate([kv[li][1], v], axis=1)
            att = np.einsum("hd,htd->ht", q, kv[li][0]) / np.sqrt(self.dh)
            att = np.exp(att - att.max(-1, keepdims=True))
            att /= att.sum(-1, keepdims=True)
            y = np.einsum("ht,htd->hd", att, kv[li][1]).reshape(self.d)
            x = x + self.w[f"blocks.{li}.proj.weight"] @ y
            h = _ln(x, self.w[f"blocks.{li}.ln2.weight"], self.w[f"blocks.{li}.ln2.bias"])
            x = x + self._moe(h[None, :], li)[0]
        return _ln(x, self.w["lnf.weight"], self.w["lnf.bias"]) @ self.w["emb.weight"].T

    def generate_stream(self, prompt_ids, max_new=120, temperature=0.7, top_p=0.9,
                 stop_ids=(5, 2), seed=None, repetition_penalty=1.12):
        rng = np.random.default_rng(seed)
        ids = list(prompt_ids)[-400:]
        logits, kv = self.prefill(ids)
        out = []
        pos = len(ids)
        for _ in range(max_new):
            lg = logits.astype(np.float64).copy()
            for t in set(out[-40:]):
                lg[t] = lg[t] / repetition_penalty if lg[t] > 0 else lg[t] * repetition_penalty
            if len(out) >= 2:  # block repeated trigrams (loops)
                seen = {(out[i], out[i+1], out[i+2]) for i in range(len(out) - 2)}
                for a, b, c in seen:
                    if (a, b) == (out[-2], out[-1]):
                        lg[c] = -1e30
            if temperature <= 0:
                nxt = int(np.argmax(lg))
            else:
                lg = lg / temperature
                order = np.argsort(-lg)
                probs = np.exp(lg[order] - lg[order].max())
                probs /= probs.sum()
                cum = np.cumsum(probs)
                keep = cum - probs < top_p
                probs = np.where(keep, probs, 0.0); probs /= probs.sum()
                nxt = int(rng.choice(order, p=probs))
            if nxt in stop_ids:
                break
            out.append(nxt)
            yield nxt
            if pos >= self.cfg["ctx"] - 1:
                break
            logits = self.step(nxt, pos, kv)
            pos += 1

    def generate(self, *args, **kwargs):
        return list(self.generate_stream(*args, **kwargs))
