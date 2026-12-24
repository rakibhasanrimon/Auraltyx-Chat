# Training Data Sources — Auraltyx AI 100M

The model was trained from scratch (random initialisation, no pretrained
weights) on the legally open material below, mixed with original questions
written for this build. No copyrighted textbook text was copied.

## 1. Bangla open corpus — 5,277,604 tokens used
- Source: Bangla NLP Corpus dataset (v0.2.0), built from Wikimedia projects:
  Bangla Wikipedia, Bangla Wikisource, Bangla Wikibooks, Bangla Wikiquote,
  and Bangla Wikivoyage.
- Licence: **CC BY-SA 4.0** (https://creativecommons.org/licenses/by-sa/4.0/).
  Attribution: the Wikimedia contributors who wrote the original texts.
  Dataset: https://huggingface.co/datasets/irfanhossainsust/bangla-nlp-corpus
- Selection for this build: 9,242 documents, about 55 MB of text, filtered
  for quality score and Bangla character ratio.

## 2. Simple English Wikipedia — 9,470,230 tokens used
- Source: wikimedia/wikipedia dataset, subset 20231101.simple.
- Licence: **CC BY-SA 3.0 / 4.0**. Attribution: Wikipedia contributors.
  https://huggingface.co/datasets/wikimedia/wikipedia
- Selection: 26,699 articles, about 35 MB of text.

## 3. Public-domain English books — 6,850,760 tokens used
- Source: Project Gutenberg (https://www.gutenberg.org), ebook IDs:
  11, 12, 16, 35, 36, 46, 55, 76, 84, 98, 113, 135, 161, 174, 203, 205,
  215, 244, 345, 514, 730, 768, 829, 1080, 1184, 1232, 1250, 1342, 1400,
  16328, 1661, 1952, 2148, 2554, 2591, 2701, 3207, 6130.
- Licence: the book texts are in the **public domain**. Project Gutenberg
  header/footer text was removed before training.
- Selection: about 25.8 MB of text.

## 4. Public-domain English grammar books — 274,383 tokens used
- "A Grammar of the English Language" by William Cobbett and
  "English Grammar" by Lindley Murray, via the Internet Archive
  (https://archive.org). Both books are in the **public domain**
  (copyright expired). OCR text was cleaned before training.

## 5. Original Bangla + English Q&A — 68,594 tokens
- 1,801 question-answer pairs written and programmatically generated for
  this build: Bangla and English grammar, Bangladeshi culture and history,
  step-by-step maths (LCM/HCF, percentage, algebra, indices, logarithms,
  statistics), HTML/CSS/JavaScript coding and code analysis, identity,
  honesty ("I do not know"), and user-name memory. Standard facts and
  common vocabulary only; wording and examples are original.
- Copyright (c) 2026 Rakib Hasan Rimon. Generator code is in `training/`.

## 6. Bangladeshi culture / history selection — 2,500,881 tokens
- 1,795 documents selected by culture/history keywords from the same Bangla
  open corpus in section 1 (Bangla Wikipedia, Wikisource, Wikibooks).
- Licence: **CC BY-SA 4.0**. Attribution: Wikimedia contributors.
  https://creativecommons.org/licenses/by-sa/4.0/

## 7. Web coding lessons (HTML, CSS, JavaScript) — 52,193 tokens
- Title: web.dev Learn HTML / Learn CSS / Learn JavaScript course pages.
- Author/source: Google web.dev contributors, https://web.dev/learn
- Licence: **Creative Commons Attribution 4.0 (CC BY 4.0)**,
  https://creativecommons.org/licenses/by/4.0/
- Pages used: learn/html, semantic-html, forms, headings-and-sections,
  learn/css, box-model, flexbox, grid, selectors, layout,
  learn/javascript, functions. Text was cleaned of navigation and markup.

## 8. Maths book — 64,239 tokens
- Title: "Prealgebra 2e". Author/source: OpenStax, Rice University,
  https://openstax.org/details/books/prealgebra-2e
- Licence: **Creative Commons Attribution 4.0 (CC BY 4.0)**,
  https://creativecommons.org/licenses/by/4.0/
- Selected sections on whole numbers, algebra language, fractions,
  decimals, percent, equations, geometry, and inequalities. Text was
  cleaned of navigation and markup. The book file itself is not included
  in this package; only the trained model weights are.

## Training mix
Phase 1 (4,096,000 tokens): Bangla corpus 40%, Simple English Wikipedia
25%, public-domain books 18%, grammar books 7%, original Q&A 10%
(sampled randomly; smaller sources repeat).
Phase 2 (instruction tuning, 330 steps, 1,351,680 tokens): original Q&A
80% + replay 20%, where replay is biased to Bangladeshi culture documents
(30%), web coding lessons (25%), maths book text (25%), and the general
corpus mix (20%).

## Tokenizer
A 16,384-piece BPE tokenizer was trained for this build on a balanced
sample of the Bangla and English text above, using SentencePiece
(Apache License 2.0). The vocabulary file is in `model/vocab.json`.
