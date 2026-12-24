# Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com
# Website: https://rakibhasanrimon.wordpress.com/
# Private educational licence - see LICENSE. Do not remove this credit.
"""Pure-Python SentencePiece-BPE compatible tokenizer (encode/decode).
Vocab pieces+scores exported from the SentencePiece model trained for this
build. SentencePiece itself is Apache-2.0; see THIRD_PARTY_LICENSES.txt.
This implementation is original code written for this package."""
import json, re, unicodedata

SPECIALS = ["<|user|>", "<|assistant|>", "<|end|>", "<|pad|>", "<unk>", "<s>", "</s>"]

class SPTokenizer:
    def __init__(self, vocab_path):
        data = json.load(open(vocab_path, encoding="utf-8"))
        self.pieces = data["pieces"]          # id -> piece
        self.scores = data["scores"]          # id -> score (merge priority)
        self.piece_to_id = {p: i for i, p in enumerate(self.pieces)}
        self.special_ids = {s: self.piece_to_id[s] for s in SPECIALS if s in self.piece_to_id}

    def _encode_chunk(self, text, dummy=True):
        # SentencePiece nmt_nfkc-ish normalisation + dummy prefix
        text = unicodedata.normalize("NFKC", text)
        text = re.sub(r"\s+", " ", text)
        if not text:
            return []
        text = ("▁" if dummy else "") + text.replace(" ", "▁")
        # initial symbols: characters, byte-fallback for unknown chars
        symbols = []
        for ch in text:
            if ch in self.piece_to_id:
                symbols.append(ch)
            else:
                for b in ch.encode("utf-8"):
                    symbols.append(f"<0x{b:02X}>")
        # BPE merges by highest score
        while len(symbols) > 1:
            best_score, best_pair = None, None
            for i in range(len(symbols) - 1):
                merged = symbols[i] + symbols[i + 1]
                pid = self.piece_to_id.get(merged)
                if pid is not None:
                    sc = self.scores[pid]
                    if best_score is None or sc > best_score:
                        best_score, best_pair = sc, (symbols[i], symbols[i + 1], merged)
            if best_pair is None:
                break
            a, b, merged = best_pair
            out, i = [], 0
            while i < len(symbols):
                if i < len(symbols) - 1 and symbols[i] == a and symbols[i + 1] == b:
                    out.append(merged); i += 2
                else:
                    out.append(symbols[i]); i += 1
            symbols = out
        return [self.piece_to_id[s] for s in symbols]

    def encode(self, text):
        ids = []
        if text.startswith(tuple(SPECIALS)) and "▁" in self.piece_to_id:
            ids.append(self.piece_to_id["▁"])
        parts = re.split("(" + "|".join(re.escape(s) for s in SPECIALS) + ")", text)
        first = True
        for part in parts:
            if part in self.special_ids:
                ids.append(self.special_ids[part]); first = False
            elif part:
                ids.extend(self._encode_chunk(part, dummy=first)); first = False
        return ids

    def decode(self, ids):
        out = []
        byte_buf = bytearray()
        def flush():
            if byte_buf:
                out.append(byte_buf.decode("utf-8", "replace")); byte_buf.clear()
        for i in ids:
            piece = self.pieces[i]
            if piece in SPECIALS:
                flush(); continue
            if re.fullmatch(r"<0x[0-9A-F]{2}>", piece):
                byte_buf.append(int(piece[3:5], 16)); continue
            flush()
            out.append(piece)
        flush()
        return "".join(out).replace("▁", " ").strip()
