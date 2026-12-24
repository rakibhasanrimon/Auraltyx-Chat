# Auraltyx Chat / Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com | https://rakibhasanrimon.wordpress.com/
"""Auraltyx AI 100M - original sparse Mixture-of-Experts Transformer decoder.
Trained from scratch. Total parameters ~99.5M; top-2 of 8 experts active
per token, so active compute is much smaller than total parameter count."""
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

CONFIG = dict(vocab=16384, d=512, layers=9, heads=8, experts=8, ff=736, topk=2, ctx=512)

class Block(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        d, h, e, ff = cfg["d"], cfg["heads"], cfg["experts"], cfg["ff"]
        self.h, self.dh, self.e, self.topk = h, d // h, e, cfg["topk"]
        self.ln1 = nn.LayerNorm(d); self.ln2 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d, bias=False)
        self.proj = nn.Linear(d, d, bias=False)
        self.router = nn.Linear(d, e, bias=False)
        self.gate = nn.Parameter(torch.empty(e, ff, d))
        self.up = nn.Parameter(torch.empty(e, ff, d))
        self.down = nn.Parameter(torch.empty(e, d, ff))
        for p in (self.gate, self.up, self.down):
            nn.init.normal_(p, std=0.02)

    def forward(self, x):
        B, T, C = x.shape
        q, k, v = self.qkv(self.ln1(x)).chunk(3, -1)
        q = q.view(B, T, self.h, self.dh).transpose(1, 2)
        k = k.view(B, T, self.h, self.dh).transpose(1, 2)
        v = v.view(B, T, self.h, self.dh).transpose(1, 2)
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        x = x + self.proj(y.transpose(1, 2).reshape(B, T, C))
        h = self.ln2(x).reshape(-1, C)
        logits = self.router(h)
        probs = F.softmax(logits.float(), -1)
        topv, topi = torch.topk(probs, self.topk, -1)
        topv = topv / topv.sum(-1, keepdim=True)
        density = F.one_hot(topi, self.e).float().mean(dim=(0, 1))
        aux = self.e * (density * probs.mean(0)).sum()
        out = torch.zeros_like(h)
        flat_i = topi.reshape(-1); flat_w = topv.reshape(-1)
        order = torch.argsort(flat_i, stable=True)
        sorted_i = flat_i[order]
        counts = torch.bincount(sorted_i, minlength=self.e).tolist()
        tok_idx = torch.arange(h.shape[0], device=h.device).repeat_interleave(self.topk)[order]
        w_sorted = flat_w[order]
        start = 0
        for e, c in enumerate(counts):
            if c == 0:
                continue
            idx = tok_idx[start:start + c]
            inp = h[idx]
            expert = self.down[e] @ (F.silu(self.gate[e] @ inp.T) * (self.up[e] @ inp.T))
            out.index_add_(0, idx, expert.float().T * w_sorted[start:start + c, None])
            start += c
        return x + out.view(B, T, C), aux

class AuraltyxModel(nn.Module):
    def __init__(self, cfg=CONFIG):
        super().__init__()
        self.cfg = cfg
        d = cfg["d"]
        self.emb = nn.Embedding(cfg["vocab"], d)
        self.pos = nn.Embedding(cfg["ctx"], d)
        self.blocks = nn.ModuleList([Block(cfg) for _ in range(cfg["layers"])])
        self.lnf = nn.LayerNorm(d)
        self.head = nn.Linear(d, cfg["vocab"], bias=False)
        self.head.weight = self.emb.weight  # tied
        scale = 1.0 / math.sqrt(2 * cfg["layers"])
        for name, p in self.named_parameters():
            if p.dim() >= 2 and not any(s in name for s in ("gate", "up", "down")):
                nn.init.normal_(p, std=0.02)
            if name.endswith("proj.weight") or name.endswith("down"):
                with torch.no_grad():
                    p.mul_(scale)

    def forward(self, idx, targets=None):
        x = self.emb(idx) + self.pos(torch.arange(idx.shape[1], device=idx.device))
        aux = 0.0
        for b in self.blocks:
            x, a = b(x); aux = aux + a
        logits = self.head(self.lnf(x))
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)).float(),
                                   targets.view(-1), ignore_index=-100)
            loss = loss + 0.01 * aux / len(self.blocks)
        return logits, loss

    def count_parameters(self):
        return sum(p.numel() for p in self.parameters())

if __name__ == "__main__":
    m = AuraltyxModel()
    print("parameters:", f"{m.count_parameters():,}")
