# Training code

Developed by Rakib Hasan Rimon.
This was built by Rakib Hasan Rimon, taking help from AI-assisted tools.

- `model.py` — sparse Mixture-of-Experts Transformer decoder definition.
- `train.py` — resumable two-phase training (phase 1 language modelling,
  phase 2 instruction tuning with corpus replay).
- `make_qa.py` — generator for the original Bangla/English Q&A data.
- `prepare_corpus.py`, `tokenize_corpus.py`, `extract_culture.py` — open
  corpus preparation and tokenisation.
- `quantize.py` — int8 quantization of the trained checkpoint.

The tokenizer is a SentencePiece BPE model (vocabulary 16,384, byte
fallback) trained on the same open Bangla/English text. Training used
PyTorch on CPU. See ../DATA_SOURCES.md for data sources and licences and
../MODEL_CARD.md for the final training numbers.
