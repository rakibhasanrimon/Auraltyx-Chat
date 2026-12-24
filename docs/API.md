# Auraltyx AI 100M — API Documentation

Developer: Rakib Hasan Rimon
Email: rakibhasanrimon77@gmail.com
Website: https://rakibhasanrimon.wordpress.com/

Base address on the same computer: `http://localhost:8765`
Through a tunnel, replace it with your public HTTPS tunnel address.

## Authentication

Create an API key in the Admin Panel (`http://localhost:8765/admin`).
Keys start with `aur_`, are shown only once, and only their SHA-256 hash
is stored. Send the key in the header:

```text
Authorization: Bearer YOUR_API_KEY
```

Some free tunnels drop the `Authorization` header. For
`POST /api/generate` only, the key may instead be sent as `api_key`
inside the JSON body over HTTPS. Never put a real key in public
frontend code, screenshots, or GitHub.

## POST /v1/chat/completions

OpenAI-compatible chat completion.

Request:

```json
{
  "model": "auraltyx-ai-100m",
  "messages": [
    { "role": "user", "content": "What is a noun?" }
  ],
  "max_tokens": 110
}
```

Response:

```json
{
  "id": "chatcmpl-auraltyx",
  "object": "chat.completion",
  "model": "auraltyx-ai-100m",
  "choices": [
    {
      "index": 0,
      "message": { "role": "assistant", "content": "..." },
      "finish_reason": "stop"
    }
  ],
  "usage": { "prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0 }
}
```

Optional fields: `temperature`, `max_tokens` (1–220), `profile_name`.

## POST /api/generate

Simple form for websites and small apps.

Request:

```json
{
  "message": "তোমার নাম কী?",
  "history": [],
  "profile_name": "Rimon"
}
```

Response:

```json
{ "reply": "...", "model": "auraltyx-ai-100m" }
```

If the user states their name, the response may include `detected_name`
so your app can remember it. Through a tunnel that drops headers, add
`"api_key": "YOUR_API_KEY"` to the JSON body instead of the header.

## POST /api/image

Gradient poster generation (not AI photo generation).

```json
{ "prompt": "Eid Mubarak", "style": "sunset", "size": "square" }
```

Returns an SVG poster in the `svg` field.

## GET /v1/models

Returns the model list. API key required.

## GET /health

No key required. Use it to check that the server or tunnel is alive:

```json
{ "status": "ok", "model": "auraltyx-ai-100m" }
```

A health reply proves the server is reachable. It does not prove a chat
answer will succeed; test with a general question as well.

## Errors

| Status | Meaning |
| --- | --- |
| 400 | Missing or invalid message |
| 401 | Invalid or missing API key |
| 403 | Admin panel accessed from outside this computer |
| 404 | Unknown path |
| 429 | Server busy with another reply — retry in a moment |

Requests are queued one at a time because inference runs on one CPU.
Reply speed depends on the owner's computer; short replies took roughly
1–5 seconds on the build computer, plus tunnel delay when used online.

## Identity answers

App name, model name, developer, email, and website questions are
answered exactly by the server:

- App name: Auraltyx Chat
- AI model: Auraltyx AI 100M
- Developer: Rakib Hasan Rimon
- Email: rakibhasanrimon77@gmail.com
- Website: https://rakibhasanrimon.wordpress.com/

General questions are answered by the model and can be wrong. See
`../MODEL_CARD.md` and `../TEST_RESULTS.md` for honest limits.
