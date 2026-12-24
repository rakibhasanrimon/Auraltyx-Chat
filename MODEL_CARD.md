# Model Card — Auraltyx AI 100M

- App name: **Auraltyx Chat**
- AI model: **Auraltyx AI 100M** (id: `auraltyx-ai-100m`)
- Developer: Rakib Hasan Rimon
- Email: rakibhasanrimon77@gmail.com
- Website: https://rakibhasanrimon.wordpress.com/
- Date: 23 December 2026
- Licence: proprietary educational licence, see LICENSE.
  Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.

Developed by Rakib Hasan Rimon.
This was built by Rakib Hasan Rimon, taking help from AI-assisted tools.

## Architecture

- Sparse Mixture-of-Experts Transformer decoder, trained from scratch
  (random initialisation, no pretrained weights).
- Exact parameters: **99,539,968** (about 100M). Only the top 2 of 8
  experts run for each token, so active compute per token is much smaller
  than the total parameter count; this is what makes CPU inference fast.
- Vocabulary 16,384 (SentencePiece BPE, byte fallback, Bangla + English),
  model width 512, 9 layers, 8 attention heads, 8 experts per layer
  (SwiGLU, expert width 736), top-2 routing, context 512, tied embeddings.
- Delivered weights: int8 per-row quantization, 100,459,474 bytes
  (about 100.5 MB). Inference is pure NumPy with a KV cache.

## Training data summary

Legally open material plus original questions; full list with licences in
DATA_SOURCES.md and THIRD_PARTY_LICENSES.txt:

- Bangla Wikimedia text (Wikipedia/Wikisource/Wikibooks/Wikiquote/
  Wikivoyage) via the Bangla NLP Corpus — CC BY-SA 4.0 — 5,277,604 tokens.
- Simple English Wikipedia — CC BY-SA 3.0/4.0 — 9,470,230 tokens.
- Public-domain English books (Project Gutenberg) — 6,850,760 tokens.
- Public-domain English grammar books (Cobbett, Murray) — 274,383 tokens.
- Bangladeshi culture/history selection from the Bangla corpus —
  CC BY-SA 4.0 — 2,500,881 tokens.
- web.dev Learn HTML/CSS/JavaScript — CC BY 4.0 — 52,193 tokens.
- OpenStax "Prealgebra 2e" selected sections — CC BY 4.0 — 64,239 tokens.
- Original Bangla/English Q&A (1,801 pairs: grammar, culture, step-by-step
  maths, HTML/CSS/JavaScript coding and code analysis, identity, honesty,
  name memory) — 68,594 tokens.

## Training

- Phase 1 (language modelling): 1,000 steps, batch 16 x 256,
  4,096,000 tokens, final EMA loss 5.8436.
- Phase 2 (instruction tuning): 330 steps, 1,351,680 tokens, final EMA
  loss 2.9475. Mix: original Q&A 80%, replay 20% (culture/coding/maths/
  general).
- Total training tokens seen: 5,447,680. Trained on CPU (bf16 autocast,
  AdamW). Training was checkpointed and resumed several times after
  machine restarts; the schedule and token counts above are the totals.

## Intended use and limits

Bangla and English grammar practice, simple general questions, Bangladeshi
culture basics, step-by-step school maths practice, and basic
HTML/CSS/JavaScript help, running locally on a personal computer, with an
API for the owner's own apps.

This is a small experimental model. It frequently gives wrong, incomplete,
or nonsense answers, especially outside its training questions. It has no
live internet, weather, or news; current Bangladesh time/date/day answers
come from the server clock. Do not rely on it for important decisions.
See TEST_RESULTS.md for honest measured test outputs.
