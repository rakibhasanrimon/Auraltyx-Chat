#!/usr/bin/env python3
# Auraltyx Chat / Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com | https://rakibhasanrimon.wordpress.com/
"""Train Auraltyx AI 100M from scratch. Resumable checkpoints.
Phase 1: mixed open corpus + grammar/Q&A. Phase 2: instruction Q&A + replay."""
import os, sys, json, time, math, argparse, random
sys.path.insert(0, "pylibs3"); sys.path.insert(0, "src")
import numpy as np
import torch
import sentencepiece as spm
from model import AuraltyxModel, CONFIG

torch.set_num_threads(4)
ap = argparse.ArgumentParser()
ap.add_argument("--phase", type=int, default=1)
ap.add_argument("--steps", type=int, default=1250)
ap.add_argument("--batch", type=int, default=16)
ap.add_argument("--seq", type=int, default=256)
ap.add_argument("--lr", type=float, default=2.5e-3)
ap.add_argument("--min-lr", type=float, default=3e-4)
ap.add_argument("--warmup", type=int, default=60)
ap.add_argument("--resume", default="")
ap.add_argument("--out", default="checkpoints")
args = ap.parse_args()
os.makedirs(args.out, exist_ok=True)
random.seed(1234 + args.phase); np.random.seed(1234 + args.phase); torch.manual_seed(1234)

sp = spm.SentencePieceProcessor(model_file="data/sp.model")
USER, ASSIST, END, PAD = 3, 4, 5, 6

sources = {}
for name in ["bangla", "simple_wiki", "gutenberg", "grammar_books", "culture", "coding", "maths"]:
    if os.path.exists(f"data/tokens/{name}.bin"):
        sources[name] = np.memmap(f"data/tokens/{name}.bin", dtype=np.uint16, mode="r")
# QA stream
qa_items = [json.loads(l) for l in open("data/qa.jsonl", encoding="utf-8")]
qa_stream = []
for r in qa_items:
    qa_stream.extend(sp.encode(f"<|user|> {r['q']} <|assistant|> {r['a']}") + [END])
sources["qa"] = np.array(qa_stream, dtype=np.uint16)
print("source tokens:", {k: len(v) for k, v in sources.items()}, flush=True)

WEIGHTS1 = [("bangla", 0.40), ("simple_wiki", 0.25), ("gutenberg", 0.18),
            ("grammar_books", 0.07), ("qa", 0.10)]

def sample_window(rng):
    r = rng.random(); acc = 0
    for name, w in WEIGHTS1:
        acc += w
        if r <= acc:
            break
    arr = sources[name]
    start = rng.randrange(0, len(arr) - args.seq - 1)
    return np.array(arr[start:start + args.seq + 1], dtype=np.int64)

def batch_phase1(rng):
    xs, ys = [], []
    for _ in range(args.batch):
        w = sample_window(rng)
        xs.append(w[:-1]); ys.append(w[1:])
    return torch.tensor(np.stack(xs)), torch.tensor(np.stack(ys))

def qa_packed(rng):
    """Pack QA examples into one sequence; loss only on answer tokens."""
    ids, labels = [], []
    while len(ids) < args.seq + 1:
        r = rng.choice(qa_items)
        prompt = sp.encode(f"<|user|> {r['q']} <|assistant|>")
        answer = sp.encode(" " + r["a"]) + [END]
        ids.extend(prompt + answer)
        labels.extend([-100] * len(prompt) + answer)
    ids, labels = ids[:args.seq + 1], labels[:args.seq + 1]
    return np.array(ids), np.array(labels)

def batch_phase2(rng):
    xs, ys = [], []
    for _ in range(args.batch):
        if rng.random() < 0.8:
            ids, labels = qa_packed(rng)
            xs.append(ids[:-1]); ys.append(labels[1:])
        else:
            # replay mix: culture / web coding / maths / general corpus
            roll = rng.random()
            special = None
            if roll < 0.30 and "culture" in sources:
                special = "culture"
            elif roll < 0.55 and "coding" in sources:
                special = "coding"
            elif roll < 0.80 and "maths" in sources:
                special = "maths"
            if special:
                arr = sources[special]
                start = rng.randrange(0, len(arr) - args.seq - 1)
                w = np.array(arr[start:start + args.seq + 1], dtype=np.int64)
            else:
                w = sample_window(rng)
            xs.append(w[:-1]); ys.append(w[1:])
    return torch.tensor(np.stack(xs)), torch.tensor(np.stack(ys))

model = AuraltyxModel()
print("parameters:", f"{model.count_parameters():,}", flush=True)
decay, no_decay = [], []
for n, p in model.named_parameters():
    (decay if p.dim() >= 2 and "emb" not in n and "router" not in n else no_decay).append(p)
opt = torch.optim.AdamW(
    [{"params": decay, "weight_decay": 0.1}, {"params": no_decay, "weight_decay": 0.0}],
    lr=args.lr, betas=(0.9, 0.95), fused=True)

start_step = 0
if args.resume and os.path.exists(args.resume):
    ck = torch.load(args.resume, map_location="cpu", weights_only=False)
    model.load_state_dict(ck["model"])
    if ck.get("phase") == args.phase and "opt" in ck:
        opt.load_state_dict(ck["opt"]); start_step = ck["step"]
    print(f"resumed {args.resume} phase={ck.get('phase')} step={start_step}", flush=True)

def lr_at(step):
    if step < args.warmup:
        return args.lr * (step + 1) / args.warmup
    t = (step - args.warmup) / max(1, args.steps - args.warmup)
    return args.min_lr + 0.5 * (args.lr - args.min_lr) * (1 + math.cos(math.pi * min(t, 1)))

def save(step, loss, final=False):
    path = f"{args.out}/phase{args.phase}_{'final' if final else 'latest'}.pt"
    tmp = path + ".tmp"
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(),
                "step": step, "phase": args.phase, "loss": loss,
                "config": CONFIG}, tmp)
    os.replace(tmp, path)
    print(f"saved {path} step={step}", flush=True)

rng = random.Random(999 + args.phase + start_step)
t0 = time.time(); ema = None; tokens_done = 0
log_path = f"{args.out}/train_phase{args.phase}.log"
for step in range(start_step, args.steps):
    for g in opt.param_groups:
        g["lr"] = lr_at(step)
    x, y = batch_phase1(rng) if args.phase == 1 else batch_phase2(rng)
    opt.zero_grad(set_to_none=True)
    with torch.autocast("cpu", dtype=torch.bfloat16):
        _, loss = model(x, y)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    tokens_done += args.batch * args.seq
    ema = loss.item() if ema is None else 0.95 * ema + 0.05 * loss.item()
    if step % 10 == 0 or step == args.steps - 1:
        el = time.time() - t0
        msg = (f"phase{args.phase} step {step}/{args.steps} loss {loss.item():.4f} "
               f"ema {ema:.4f} lr {lr_at(step):.2e} {tokens_done/max(el,1):.0f} tok/s elapsed {el:.0f}s")
        print(msg, flush=True)
        with open(log_path, "a") as f: f.write(msg + "\n")
    if (step + 1) % 50 == 0:
        save(step + 1, ema)
save(args.steps, ema, final=True)
print(f"DONE phase{args.phase} steps={args.steps} ema_loss={ema:.4f} "
      f"tokens={args.steps*args.batch*args.seq:,} time={time.time()-t0:.0f}s", flush=True)
