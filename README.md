# Auraltyx Chat — Auraltyx AI 100M

**A small Bangla + English AI model, trained from scratch, running fully on your own computer.**

- **App name:** Auraltyx Chat
- **AI model:** Auraltyx AI 100M (`auraltyx-ai-100m`)
- **Developer:** Rakib Hasan Rimon
- **Email:** rakibhasanrimon77@gmail.com
- **Website:** https://rakibhasanrimon.wordpress.com/
- **Licence:** Proprietary educational licence — see [LICENSE](LICENSE)

> This was built by Rakib Hasan Rimon, taking help from AI-assisted tools.

![Auraltyx Chat running locally](screenshots/ui_running.png)

## What this is

Auraltyx Chat is a complete local AI product, not only a model file:

1. **Auraltyx AI 100M** — a 99,539,968-parameter Sparse Mixture-of-Experts
   Transformer, trained from random initialisation. No pretrained weights
   from another model were used.
2. **Chat app** — English interface, Bangla + English replies, streaming
   answers, name memory, and exact identity replies.
3. **Admin Panel** — password-protected, local-only panel to create, name,
   track, revoke, and delete API keys.
4. **Personal API** — OpenAI-compatible endpoint, so the owner can use the
   model from their own websites and apps.
5. **Art / Poster Generator** — local gradient poster generation with PNG
   and SVG download. This is poster art, not AI photo generation.
6. **Training code** — corpus preparation, tokenizer, model, training,
   question generation, and quantization code are included in `training/`.

No internet is needed for local chatting, and chat data does not leave the
computer unless the owner deliberately starts a tunnel.

## Model at a glance

| Item | Value |
| --- | --- |
| Parameters | **99,539,968** (about 100M) |
| Architecture | Sparse Mixture-of-Experts Transformer decoder |
| Layers | 9 |
| Model width | 512 |
| Attention heads | 8 |
| Experts | 8 per layer, top-2 routing |
| Expert type | SwiGLU, expert width 736 |
| Vocabulary | 16,384 SentencePiece BPE, byte fallback |
| Context length | 512 tokens |
| Languages | Bangla + English |
| Delivered weights | int8 per-row quantized, 100,459,474 bytes |
| Inference | Pure NumPy with KV cache, CPU only |
| Training tokens seen | 5,447,680 |
| Final training loss | Phase 1 EMA 5.8436 → Phase 2 EMA 2.9475 |

Only 2 of the 8 experts run for each token. That sparse routing is why a
100M-parameter model can answer on an ordinary CPU without a GPU.

Full details: [MODEL_CARD.md](MODEL_CARD.md) ·
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) ·
[DATA_SOURCES.md](DATA_SOURCES.md) ·
[TEST_RESULTS.md](TEST_RESULTS.md)

## Honest limits — read this first

This is a small experimental model, not a large commercial AI.

- Answers can be wrong, incomplete, or nonsense, especially on hard, new,
  or out-of-training questions.
- Grammar, culture basics, school maths practice, and basic
  HTML/CSS/JavaScript help are its intended areas.
- It has no live internet, weather, or news. Bangladesh time/date/day
  answers come from the server clock (Asia/Dhaka), not from the model.
- Identity, developer, email, and website answers are exact server-side
  replies, because a small model can garble exact names and addresses.
- Do not rely on it for medical, legal, financial, or other important
  decisions. Always check important answers with a trusted source.

Measured examples, including failures, are kept in
[TEST_RESULTS.md](TEST_RESULTS.md). Nothing there is cherry-picked to look
like a large model.

## Model weights — GitHub Releases, not the repo

The weights file `model/weights.npz` (about 100 MB) is **not** stored in
this repository, because of GitHub per-file size limits and to keep the
repo clean and fast to clone.

1. Open this project's **GitHub Releases** page.
2. Download `weights.npz` from the latest release.
3. Put it in the `model/` folder, so the path is `model/weights.npz`.
4. Verify the SHA256 checksum in [SHA256SUMS.txt](SHA256SUMS.txt) before
   running.

No admin password, API key, or private user data is included in this
package. On first run, open **Access Admin** and set your own password.

## Run it (Windows)

1. Download the repository ZIP from GitHub (**Code → Download ZIP**) and
   unzip it anywhere, for example on your Desktop.
2. Download `weights.npz` from Releases and put it in `model/`.
3. Double-click **START.bat**.
4. Keep the black window open. The browser opens the chat page
   automatically. If it does not, open http://localhost:8765
5. To stop the app, close the black window.

Requirements: Windows, Python 3 with "Add python.exe to PATH" ticked, and
about 1 GB free disk space. NumPy is installed automatically on first run
if missing (internet needed once). No GPU is required.

## Use the API in your own apps

Create a key in the Admin Panel. Keys start with `aur_`, are shown only
once, and only their SHA-256 hash is stored on the computer. Keep keys
secret and never put a real key in public frontend code or in GitHub.

```js
const res = await fetch("http://localhost:8765/v1/chat/completions", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "Authorization": "Bearer YOUR_API_KEY"
  },
  body: JSON.stringify({
    model: "auraltyx-ai-100m",
    messages: [{ role: "user", content: "What is a noun?" }]
  })
});
const data = await res.json();
console.log(data.choices[0].message.content);
```

| Endpoint | Key needed | Purpose |
| --- | --- | --- |
| `POST /v1/chat/completions` | Yes | OpenAI-compatible chat |
| `POST /api/generate` | Yes | Simple `{message}` → `{reply}` |
| `POST /api/image` | Yes | SVG poster generation |
| `GET /v1/models` | Yes | Model list |
| `GET /health` | No | Server / tunnel health check |

Full request and response examples: [docs/API.md](docs/API.md)

Requests are queued one at a time because the model runs on one CPU.
CORS is enabled for the owner's own web apps.

## Phone and internet access

- **Same Wi-Fi:** run **START_LAN.bat**. Your phone can use the LAN
  address with an API key. The Admin Panel stays on this computer only.
  Use LAN mode only on your own trusted Wi-Fi. Never port-forward the
  port directly to the internet, and never share your real IP address.
- **Internet:** run **START_TUNNEL.bat** (Cloudflare) or
  **START_TUNNEL_SERVEO.bat** (Serveo) to get a temporary public HTTPS
  address for the API. Your PC, the server window, and the tunnel window
  must all stay on. Free tunnel addresses change when the tunnel restarts,
  so update your web app setting each time. Some free tunnels block
  server-to-server calls or drop the `Authorization` header; for that
  reason `/api/generate` also accepts the key as `api_key` inside the
  JSON body over the encrypted HTTPS connection.

The Admin Panel is blocked through tunnels. Only API calls with a valid
key work from the internet.

## Repository layout

```text
Auraltyx-Chat/
├── START.bat                  Normal start (this computer only)
├── START_LAN.bat              Same Wi-Fi phone access
├── START_TUNNEL.bat           Public HTTPS API (Cloudflare tunnel)
├── START_TUNNEL_SERVEO.bat    Public HTTPS API (Serveo tunnel)
├── app/                       Server, chat UI, admin panel, art generator
├── model/                     config.json + vocab.json (weights in Releases)
├── training/                  Corpus, tokenizer, model, training, quantize
├── docs/                      API and architecture documentation
├── screenshots/               Real running screenshots
├── README.md                  This file
├── MODEL_CARD.md              Model facts, data, training, limits
├── DATA_SOURCES.md            Training data and licences
├── TEST_RESULTS.md            Honest measured test outputs
├── THIRD_PARTY_LICENSES.txt   Open-source component licences
├── SHA256SUMS.txt             File checksums
└── LICENSE                    Proprietary educational licence
```

## Training summary

- **Data:** legally open Bangla and English books and Wikimedia text,
  plus 1,801 original Bangla/English Q&A pairs. Every source and licence
  is listed in [DATA_SOURCES.md](DATA_SOURCES.md).
- **Phase 1 — language modelling:** 1,000 steps, 4,096,000 tokens,
  final EMA loss 5.8436.
- **Phase 2 — instruction tuning:** 330 steps, 1,351,680 tokens,
  final EMA loss 2.9475.
- **Total:** 5,447,680 training tokens seen, trained on CPU with bf16
  autocast and AdamW, then int8-quantized for delivery.

## Security rules for owners

- Never commit `data/`, API keys, admin passwords, or `.env` files.
  The included `.gitignore` already excludes them — do not remove those
  lines.
- Never share your real IP address. Share only a tunnel link, and close
  the tunnel when you are done.
- Revoke any API key that was pasted into a public place, then create a
  fresh one in the Admin Panel.
- Keep the Admin Panel local. It is designed to refuse non-local access.

## Citation

```text
Rakib Hasan Rimon (2026). Auraltyx Chat — Auraltyx AI 100M:
a 99,539,968-parameter Bangla + English Sparse Mixture-of-Experts
Transformer trained from scratch, with a local chat app, admin panel,
and personal API. https://rakibhasanrimon.wordpress.com/
```

## Licence and credit

Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.

Developed by Rakib Hasan Rimon.
Email: rakibhasanrimon77@gmail.com
Website: https://rakibhasanrimon.wordpress.com/

Personal educational use on your own computer is allowed under
[LICENSE](LICENSE). Copying, redistributing, selling, removing the
developer credit, or claiming authorship is not allowed without prior
written permission. Open-source components and training data keep their
own licences; see [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt)
and [DATA_SOURCES.md](DATA_SOURCES.md).
