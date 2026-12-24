#!/usr/bin/env python3
# Auraltyx Chat / Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com | https://rakibhasanrimon.wordpress.com/
"""Quantize trained checkpoint to int8 (per-row scales) for the ZIP."""
import sys, os, json
sys.path.insert(0, "src")
import numpy as np
import torch
from model import CONFIG

ckpt_path = sys.argv[1]
out_dir = "package/Auraltyx-AI-100M/model"
os.makedirs(out_dir, exist_ok=True)
ck = torch.load(ckpt_path, map_location="cpu", weights_only=False)
sd = ck["model"]
arrays = {}
total = 0
for name, tensor in sd.items():
    if name == "head.weight":
        continue  # tied with emb.weight
    a = tensor.float().numpy()
    total += a.size
    if a.ndim >= 2 and "router" not in name:
        if a.ndim == 3:
            scale = np.maximum(np.abs(a).max(axis=2), 1e-12) / 127.0
            q = np.round(a / scale[:, :, None]).clip(-127, 127).astype(np.int8)
        else:
            scale = np.maximum(np.abs(a).max(axis=1), 1e-12) / 127.0
            q = np.round(a / scale[:, None]).clip(-127, 127).astype(np.int8)
        arrays[name + "__q"] = q
        arrays[name + "__s"] = scale.astype(np.float32)
    else:
        arrays[name] = a.astype(np.float32)
np.savez(os.path.join(out_dir, "weights.npz"), **arrays)
json.dump(CONFIG, open(os.path.join(out_dir, "config.json"), "w"), indent=1)
size = os.path.getsize(os.path.join(out_dir, "weights.npz"))
print(f"parameters stored: {total:,}")
print(f"weights.npz: {size:,} bytes ({size/1e6:.1f} MB)")
print("checkpoint step/phase/loss:", ck.get("step"), ck.get("phase"), ck.get("loss"))
