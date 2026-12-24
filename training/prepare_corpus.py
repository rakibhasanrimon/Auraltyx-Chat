#!/usr/bin/env python3
# Auraltyx Chat / Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com | https://rakibhasanrimon.wordpress.com/
"""Prepare legally-open training corpus text files from downloaded sources.
Bangla: CC BY-SA corpus (Wikimedia). English: Simple Wikipedia (CC BY-SA),
Project Gutenberg public-domain books, public-domain grammar books (archive.org).
Original Q&A from make_qa.py."""
import os, re, json, hashlib, random
os.environ.setdefault("PYTHONPATH", "pylibs")
import sys
sys.path.insert(0, "pylibs")
import pyarrow.parquet as pq

random.seed(42)
os.makedirs("data/text", exist_ok=True)
stats = {}

def clean(t):
    t = t.replace("\r\n", "\n").replace("\r", "\n")
    t = re.sub(r"\n{3,}", "\n\n", t)
    t = re.sub(r"[ \t]{2,}", " ", t)
    return t.strip()

def write(name, docs, target_bytes):
    path = f"data/text/{name}.txt"
    total = 0; n = 0
    with open(path, "w", encoding="utf-8") as f:
        for d in docs:
            if total >= target_bytes: break
            d = clean(d)
            if len(d) < 200: continue
            chunk = d + "\n<|end|>\n"
            f.write(chunk); total += len(chunk.encode("utf-8")); n += 1
    stats[name] = {"docs": n, "bytes": total}
    print(name, n, total, flush=True)

# --- Bangla corpus (CC BY-SA 4.0, Wikimedia sources) ---
def bangla_docs():
    f = pq.ParquetFile("data/raw/bangla_corpus_train.parquet")
    rows = []
    for batch in f.iter_batches(batch_size=2000, columns=["id","text","source","quality_score","bangla_character_ratio","word_count"]):
        d = batch.to_pylist()
        for r in d:
            if (r["quality_score"] or 0) >= 0.85 and (r["bangla_character_ratio"] or 0) >= 0.7 and 50 <= (r["word_count"] or 0) <= 4000:
                h = int(hashlib.md5(r["id"].encode()).hexdigest()[:8], 16)
                rows.append((h, r["source"], r["text"]))
    rows.sort(key=lambda x: x[0])
    from collections import Counter
    print("bangla candidates", len(rows), Counter(s for _, s, _ in rows))
    stats["bangla_sources"] = dict(Counter(s for _, s, _ in rows))
    for _, _, t in rows:
        yield t
write("bangla", bangla_docs(), 55_000_000)

# --- Simple English Wikipedia (CC BY-SA) ---
def simple_docs():
    f = pq.ParquetFile("data/raw/simple_wikipedia.parquet")
    print("simple schema", f.schema.names, f.metadata.num_rows)
    rows = []
    for batch in f.iter_batches(batch_size=2000, columns=["text","title"]):
        for r in batch.to_pylist():
            t = r["text"] or ""
            if 300 <= len(t) <= 20000:
                h = int(hashlib.md5((r["title"] or "").encode()).hexdigest()[:8], 16)
                rows.append((h, t))
    rows.sort(key=lambda x: x[0])
    print("simple candidates", len(rows))
    for _, t in rows:
        yield t
write("simple_wiki", simple_docs(), 35_000_000)

# --- Gutenberg public-domain books ---
def gutenberg_docs():
    for fn in sorted(os.listdir("data/raw/gutenberg")):
        if not fn.endswith(".txt"): continue
        t = open(f"data/raw/gutenberg/{fn}", encoding="utf-8", errors="ignore").read()
        m = re.search(r"\*\*\* START OF.*?\*\*\*", t, re.S)
        if m: t = t[m.end():]
        m = re.search(r"\*\*\* END OF", t)
        if m: t = t[:m.start()]
        # split into ~6000 char chunks
        for i in range(0, len(t), 6000):
            yield t[i:i+6000]
write("gutenberg", gutenberg_docs(), 30_000_000)

# --- Public-domain English grammar books (OCR, cleaned) ---
def grammar_docs():
    for fn in ["cobbett_grammar.txt", "murray_grammar.txt"]:
        t = open(f"data/raw/{fn}", encoding="utf-8", errors="ignore").read()
        lines = []
        for line in t.split("\n"):
            s = line.strip()
            if len(s) < 25: continue
            alpha = sum(c.isalpha() or c.isspace() for c in s)
            if alpha / max(len(s),1) < 0.82: continue
            lines.append(s)
        text = "\n".join(lines)
        for i in range(0, len(text), 6000):
            yield text[i:i+6000]
write("grammar_books", grammar_docs(), 5_000_000)

json.dump(stats, open("data/text/stats.json","w"), indent=1, ensure_ascii=False)
print(stats)
