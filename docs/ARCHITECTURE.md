# Auraltyx AI 100M — Architecture

Developer: Rakib Hasan Rimon
Email: rakibhasanrimon77@gmail.com
Website: https://rakibhasanrimon.wordpress.com/

## Overview

```text
User question (Bangla / English)
        |
        v
SentencePiece BPE tokenizer (16,384 vocab, byte fallback)
        |
        v
Token embeddings (width 512, tied output head)
        |
        v
9 x Transformer block
  - 8-head self-attention, context 512, KV cache at inference
  - Sparse Mixture-of-Experts feed-forward:
      router picks top-2 of 8 SwiGLU experts (expert width 736)
        |
        v
Next-token sampling (temperature / top-p) -> streamed reply
```

## Exact configuration

From `model/config.json`:

```json
{
  "vocab": 16384,
  "d": 512,
  "layers": 9,
  "heads": 8,
  "experts": 8,
  "ff": 736,
  "topk": 2,
  "ctx": 512
}
```

- Exact parameter count: **99,539,968**
- Trained from scratch with random initialisation; no pretrained weights
- Delivered weights: int8 per-row quantization, 100,459,474 bytes
- Inference: pure NumPy (`app/model_numpy.py`) with a KV cache, CPU only

## Why Mixture-of-Experts

A dense 100M model would run every parameter for every token. With
top-2 routing over 8 experts, only a fraction of the feed-forward
parameters are active per token, so the model keeps 100M parameters of
capacity while answering at small-model CPU speed. The trade-off is
that each expert sees less training data, which is one reason answers
outside the training material can be weak.

## Server design

`app/server.py` is a Python standard-library HTTP server bound to
127.0.0.1 by default:

- Chat UI at `/`, Admin Panel at `/admin` (local computer only)
- Streaming chat at `/api/chat/stream`
- Key-protected public API: `/v1/chat/completions`, `/api/generate`,
  `/api/image`, `/v1/models`
- `/health` for tunnel and uptime checks
- One generation at a time, with a small queue, because inference is
  single-CPU
- Exact server-side replies for identity, developer, email, website,
  Bangladesh clock, and remembered-name questions, so exact strings are
  never garbled by the model
- API keys are stored only as SHA-256 hashes in `data/api_keys.json`;
  the admin password is stored as a salted PBKDF2 hash. The `data/`
  folder must never be committed to GitHub.

## Training pipeline

Code in `training/`:

1. `prepare_corpus.py` — builds the open-licence Bangla/English corpus
   listed in `../DATA_SOURCES.md`
2. `make_qa.py` — generates the 1,801 original Q&A pairs
3. `tokenize_corpus.py` — SentencePiece BPE training and tokenization
4. `model.py` + `train.py` — MoE Transformer and two-phase training
   (language modelling, then instruction tuning)
5. `quantize.py` — int8 per-row quantization for delivery

Training totals: 5,447,680 tokens seen; Phase 1 final EMA loss 5.8436,
Phase 2 final EMA loss 2.9475. See `../MODEL_CARD.md` for the full
record and `../TEST_RESULTS.md` for measured behaviour, including
failures.
