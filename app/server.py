# Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com
# Website: https://rakibhasanrimon.wordpress.com/
# Private educational licence - see LICENSE. Do not remove this credit.
#!/usr/bin/env python3
"""Auraltyx AI 100M local server.

- Chat UI at / (liquid-glass, opens in your browser automatically)
- Admin panel at /admin (password protected, manage API keys)
- API for your own apps:
    POST /v1/chat/completions   (OpenAI-compatible, API key required)
    POST /api/generate          (simple {message} -> {reply}, API key required)
    GET  /v1/models             (API key required)

Runs on your own computer only (127.0.0.1). Python standard library plus
NumPy for the model. Developer: Rakib Hasan Rimon
(rakibhasanrimon77@gmail.com, https://rakibhasanrimon.wordpress.com/).
"""
import json
import os
import re
import sys
import socket
import threading
import time
from datetime import datetime, timedelta, timezone
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "app"))

for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, str(min(4, os.cpu_count() or 2)))
try:
    import numpy  # noqa: F401  (checked early for a clear error message)
except ImportError:
    print("NumPy is not installed. Please run START.bat again, or run:")
    print("    python -m pip install numpy")
    sys.exit(1)

from sp_tokenizer import SPTokenizer
from model_numpy import NumpyModel
import api_admin
import art

print("Loading Auraltyx AI 100M model, please wait...")
try:
    tokenizer = SPTokenizer(os.path.join(BASE, "model", "vocab.json"))
    model = NumpyModel(os.path.join(BASE, "model"))
except Exception as exc:
    print(f"Could not load the model files: {exc}")
    print("Please make sure the model folder is next to START.bat and try again.")
    sys.exit(1)
print("Model loaded.")

# One generation at a time (single CPU model); small queue for API callers.
gen_lock = threading.Lock()
queue_state = {"waiting": 0}
queue_lock = threading.Lock()
MAX_QUEUE = 8

BLOCKED = [
    r"make (a )?bomb", r"build (a )?bomb", r"explosive",
    r"hack (into|someone|an account)", r"steal (a )?password",
    r"বোমা বান", r"বিস্ফোরক", r"হ্যাক কর", r"পাসওয়ার্ড চুরি",
]
REFUSAL_EN = ("I cannot help with that because it can harm people. "
              "I can help you learn science, grammar, or computer skills in a safe way instead.")
REFUSAL_BN = ("এ বিষয়ে আমি সাহায্য করতে পারি না, কারণ এতে মানুষের ক্ষতি হতে পারে। "
              "তার বদলে আমি তোমাকে বিজ্ঞান, ব্যাকরণ বা নিরাপদ কম্পিউটার দক্ষতা শিখতে সাহায্য করতে পারি।")


LAN_MODE = os.environ.get("AURALTYX_LAN") == "1" or "--lan" in sys.argv


def lan_ip():
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]
        sock.close()
        return ip
    except Exception:
        return None


def blocked_reply(message):
    low = message.lower()
    for pattern in BLOCKED:
        if re.search(pattern, low):
            return REFUSAL_BN if re.search(r"[\u0980-\u09ff]", message) else REFUSAL_EN
    return None



def looks_like_identity(text):
    """True if a reply is the identity/developer block (model overfit)."""
    low = (text or "").lower()
    markers = ["app name:", "ai model: auraltyx", "developer: rakib",
               "rakibhasanrimon77", "rakibhasanrimon.wordpress",
               "অ্যাপের নাম", "ai মডেল: auraltyx"]
    hits = sum(1 for m in markers if m in low)
    return hits >= 2 or low.strip().startswith("app name:")


def build_prompt(message, history, profile_name=None):
    prompt = ""
    if profile_name:
        prompt += f"<|user|> My name is {profile_name}. <|assistant|> Nice to meet you, {profile_name}.<|end|> "
    for turn in (history or [])[-3:]:
        if turn.get("role") == "user":
            prompt += f"<|user|> {turn.get('text', '')} "
        elif turn.get("role") == "assistant":
            if looks_like_identity(turn.get("text", "")):
                continue
            prompt += f"<|assistant|> {turn.get('text', '')}<|end|> "
    if not prompt.endswith(f"<|user|> {message} "):
        prompt += f"<|user|> {message} "
    return prompt + "<|assistant|>"


def clean_output(text):
    """Remove special tokens and repeated lines from model output."""
    for special in ("<|user|>", "<|assistant|>", "<|end|>", "<|pad|>", "<unk>"):
        text = text.replace(special, " ")
    lines, seen = [], set()
    for line in text.split("\n"):
        line = line.strip()
        if line and line not in seen:
            lines.append(line); seen.add(line)
    return " ".join(lines).strip()


def extract_name(message):
    """If the user states their name, return it so the web app can save it."""
    import re
    m = re.search(r"(?:my name is|i am|আমার নাম)\s+([A-Za-z\u0980-\u09ff]{2,30})", message, re.I)
    if m and m.group(1).lower() not in ("a", "an", "the", "not", "sorry", "fine", "good",
                                        "কী", "কি", "what"):
        return m.group(1)
    return None


def clock_reply(message):
    """Answer current time/date/day questions from the system clock (Asia/Dhaka).
    The model has no clock, so the server handles these directly."""
    text = message.strip().lower()
    asks_time = any(k in text for k in [
        "what time", "current time", "time now", "time in bangladesh",
        "কয়টা বাজে", "কটা বাজে", "এখন সময়", "সময় কত"])
    asks_date = any(k in text for k in [
        "what date", "today's date", "current date", "date today",
        "আজকের তারিখ", "আজ কত তারিখ", "তারিখ কত"])
    asks_day = any(k in text for k in [
        "what day", "which day", "day today", "আজ কী বার", "আজ কি বার", "কী বার আজ"])
    if not (asks_time or asks_date or asks_day):
        return None
    try:
        from zoneinfo import ZoneInfo
        now = datetime.now(ZoneInfo("Asia/Dhaka"))
    except Exception:
        now = datetime.now(timezone(timedelta(hours=6)))
    bangla = any("\u0980" <= ch <= "\u09ff" for ch in message)
    if bangla:
        days = ["সোমবার", "মঙ্গলবার", "বুধবার", "বৃহস্পতিবার", "শুক্রবার", "শনিবার", "রবিবার"]
        months = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই",
                  "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]
        hour12 = now.hour % 12 or 12
        period = "রাত" if now.hour < 5 else "সকাল" if now.hour < 12 else "দুপুর" if now.hour < 16 else \
            "বিকেল" if now.hour < 18 else "সন্ধ্যা" if now.hour < 20 else "রাত"
        return (f"এখন বাংলাদেশে {period} {hour12}:{now.minute:02d} বাজে। "
                f"আজ {days[now.weekday()]}, {now.day} {months[now.month - 1]} {now.year}।")
    return (f"It is now {now.strftime('%I:%M %p')} in Bangladesh (Asia/Dhaka). "
            f"Today is {now.strftime('%A, %d %B %Y')}.")


def identity_reply(message, profile_name=None):
    """Answer identity and name questions exactly, like the clock.
    The small model can garble the website address, so these fixed
    facts come from the server instead of generation."""
    text = message.strip().lower()
    bangla = any("\u0980" <= ch <= "\u09ff" for ch in message)
    asks_my_name = any(k in text for k in [
        "what is my name", "what's my name", "আমার নাম কী", "আমার নাম কি"])
    if asks_my_name:
        if profile_name:
            return (f"তোমার নাম {profile_name}।" if bangla
                    else f"Your name is {profile_name}.")
        return ("তুমি এখনো তোমার নাম বলোনি। বললে আমি মনে রাখব।" if bangla
                else "You have not told me your name yet. Tell me and I will remember it.")
    stated = extract_name(message)
    if stated and len(message.strip()) <= 40 and "?" not in message and "কী" not in message:
        return (f"ঠিক আছে, {stated}। তোমার নাম মনে রাখলাম।" if bangla
                else f"Okay, {stated}. I will remember your name.")
    asks_identity = bool(re.search(
        r"(what'?s your name|what is your name|who are you|who (made|created|developed|built) you"
        r"|your developer|who is your (developer|creator|owner)|your (email|website)"
        r"|give your details|about yourself"
        r"|তোমার নাম (কী|কি)|তুমি কে|কে (বানিয়েছে|তৈরি করেছে|বানালো)"
        r"|তোমার (ডেভেলপার|developer|ইমেইল|email|ওয়েবসাইট|website|তথ্য)"
        r"|developer কে|ডেভেলপার কে)", text))
    if not asks_identity:
        return None
    if bangla:
        return ("অ্যাপের নাম: Auraltyx Chat। AI মডেল: Auraltyx AI 100M। "
                "Developer: Rakib Hasan Rimon। "
                "Email: rakibhasanrimon77@gmail.com। "
                "Website: https://rakibhasanrimon.wordpress.com/")
    return ("App name: Auraltyx Chat. AI model: Auraltyx AI 100M. "
            "Developer: Rakib Hasan Rimon. "
            "Email: rakibhasanrimon77@gmail.com. "
            "Website: https://rakibhasanrimon.wordpress.com/")


def generate_reply(message, history, temperature=0.3, max_new=110, profile_name=None):
    """Generate one reply. Returns (text, error, input_tokens, output_tokens)."""
    refusal = blocked_reply(message)
    if refusal:
        return refusal, None, 0, 0
    clock = clock_reply(message)
    if clock:
        return clock, None, 0, 0
    identity = identity_reply(message, profile_name)
    if identity:
        return identity, None, 0, 0
    with queue_lock:
        if queue_state["waiting"] >= MAX_QUEUE:
            return None, 429, 0, 0
        queue_state["waiting"] += 1
    try:
        acquired = gen_lock.acquire(timeout=180)
        if not acquired:
            return None, 429, 0, 0
        try:
            ids = tokenizer.encode(build_prompt(message, history, profile_name))
            out = model.generate(ids, max_new=max_new, temperature=temperature, top_p=0.9)
            text = clean_output(tokenizer.decode(out))
            if looks_like_identity(text):
                # Identity was not asked for; regenerate once, hotter, new seed.
                out = model.generate(ids, max_new=max_new, temperature=0.8,
                                     top_p=0.95, seed=int(time.time()) % 100000)
                text = clean_output(tokenizer.decode(out))
            if looks_like_identity(text):
                bangla = any("\u0980" <= ch <= "\u09ff" for ch in message)
                text = ("এটা নিয়ে আমি এখনো নিশ্চিত নই। আরেকটু সহজ করে জিজ্ঞেস করো।"
                        if bangla else
                        "I am not sure about that yet. Please ask in a simpler way.")
        finally:
            gen_lock.release()
    finally:
        with queue_lock:
            queue_state["waiting"] -= 1
    return (text or "Sorry, I could not answer that. Please ask in a simpler way.",
            None, len(ids), len(out))


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    # ---------- helpers ----------
    def send_json(self, obj, status=200, extra_headers=None):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, x-api-key")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        for k, v in (extra_headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def send_file(self, path, content_type):
        try:
            with open(path, "rb") as f:
                body = f.read()
        except OSError:
            self.send_json({"error": "file not found"}, 404)
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b"{}"
        try:
            return json.loads(raw or b"{}")
        except Exception:
            return {}

    def session_token(self):
        cookie = self.headers.get("Cookie", "")
        for part in cookie.split(";"):
            part = part.strip()
            if part.startswith("admin_session="):
                return part.split("=", 1)[1]
        return None

    def is_direct_localhost(self):
        """True only for a direct connection from this computer.
        Tunnel/proxy requests also arrive from 127.0.0.1, but they carry
        forwarding headers, so those are treated as public, not local."""
        if self.client_address[0] not in ("127.0.0.1", "::1"):
            return False
        forwarded = ("cf-connecting-ip", "x-forwarded-for", "x-forwarded-host",
                     "x-real-ip", "forwarded")
        return not any(self.headers.get(h) for h in forwarded)

    def require_admin(self):
        # Admin panel is localhost-only, even in LAN/tunnel mode.
        if not self.is_direct_localhost():
            self.send_json({"error": "admin panel is only available on this computer"}, 403)
            return False
        if api_admin.valid_session(self.session_token()):
            return True
        self.send_json({"error": "admin login required"}, 401)
        return False

    def api_key_from_headers(self):
        auth = self.headers.get("Authorization", "")
        if auth.lower().startswith("bearer "):
            return auth[7:].strip()
        return self.headers.get("x-api-key", "").strip()

    def require_api_key(self, body_key=""):
        # Some free tunnels strip the Authorization header, so the
        # Netlify bridge may also send the key inside the JSON body.
        record = api_admin.authenticate_key(
            self.api_key_from_headers() or str(body_key or "").strip())
        if record is None:
            self.send_json({"error": {"message": "Invalid or missing API key.",
                                      "type": "invalid_request_error"}}, 401)
            return None
        return record

    # ---------- routes ----------
    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, x-api-key")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.end_headers()

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_file(os.path.join(BASE, "app", "index.html"), "text/html; charset=utf-8")
        elif self.path == "/admin":
            if not self.is_direct_localhost():
                self.send_json({"error": "admin panel is only available on this computer"}, 403)
            else:
                self.send_file(os.path.join(BASE, "app", "admin.html"), "text/html; charset=utf-8")
        elif self.path == "/admin/status":
            if not self.is_direct_localhost():
                self.send_json({"error": "admin panel is only available on this computer"}, 403)
            else:
                self.send_json({"setup_required": not api_admin.password_is_set()})
        elif self.path == "/admin/keys":
            if self.require_admin():
                ip = lan_ip() if LAN_MODE else None
                self.send_json({"keys": api_admin.public_keys(),
                                "totals": api_admin.usage_totals(),
                                "lan_mode": LAN_MODE,
                                "lan_url": f"http://{ip}:{self.server.server_port}" if ip else None})
        elif self.path == "/v1/models":
            if self.require_api_key():
                self.send_json({"object": "list", "data": [
                    {"id": "auraltyx-ai-100m", "object": "model",
                     "owned_by": "Rakib Hasan Rimon"}]})
        elif self.path == "/health":
            self.send_json({"status": "ok", "model": "auraltyx-ai-100m"})
        else:
            self.send_json({"error": "not found"}, 404)

    def do_DELETE(self):
        m = re.fullmatch(r"/admin/keys/([A-Za-z0-9]+)", self.path)
        if m and self.require_admin():
            ok = api_admin.delete_key(m.group(1))
            self.send_json({"deleted": ok}, 200 if ok else 404)
        elif not m:
            self.send_json({"error": "not found"}, 404)

    def do_POST(self):
        # ----- admin -----
        if self.path == "/admin/setup":
            if not self.is_direct_localhost():
                self.send_json({"error": "admin panel is only available on this computer"}, 403)
                return
            data = self.read_json()
            if api_admin.set_initial_password(str(data.get("password", ""))):
                self.send_json({"ok": True})
            else:
                self.send_json({"error": "password already set or shorter than 8 characters"}, 400)
            return
        if self.path == "/admin/login":
            data = self.read_json()
            if api_admin.check_admin_password(str(data.get("password", ""))):
                token = api_admin.create_session()
                self.send_json({"ok": True}, extra_headers={
                    "Set-Cookie": f"admin_session={token}; HttpOnly; SameSite=Strict; Path=/"})
            else:
                time.sleep(0.6)  # slow down password guessing
                self.send_json({"error": "Wrong password."}, 401)
            return
        if self.path == "/admin/logout":
            api_admin.drop_session(self.session_token())
            self.send_json({"ok": True})
            return
        if self.path == "/admin/keys":
            if self.require_admin():
                data = self.read_json()
                plain, record = api_admin.create_key(str(data.get("name", "")))
                self.send_json({"key": plain,
                                "record": {k: v for k, v in record.items() if k != "hash"}})
            return
        m = re.fullmatch(r"/admin/keys/([A-Za-z0-9]+)/revoke", self.path)
        if m:
            if self.require_admin():
                ok = api_admin.revoke_key(m.group(1))
                self.send_json({"revoked": ok}, 200 if ok else 404)
            return
        if self.path == "/admin/change-password":
            if self.require_admin():
                data = self.read_json()
                ok, msg = api_admin.change_admin_password(
                    str(data.get("current", "")), str(data.get("new", "")))
                self.send_json({"message": msg} if ok else {"error": msg}, 200 if ok else 400)
            return

        # ----- chat UI (local, no key) -----
        if self.path == "/api/chat":
            data = self.read_json()
            message = str(data.get("message", ""))[:500].strip()
            if not message:
                self.send_json({"reply": "Please write a question first."})
                return
            text, err, _, _ = generate_reply(message, data.get("history", []), profile_name=data.get("profile_name") or data.get("name"))
            if err:
                self.send_json({"reply": "I am busy answering other requests. Please try again in a moment."}, 429)
            else:
                self.send_json({"reply": text, "detected_name": extract_name(message)})
            return
        if self.path == "/api/chat/stream":
            self.handle_chat_stream()
            return

        # ----- art generator (local UI, no key) -----
        if self.path == "/api/art":
            data = self.read_json()
            svg, w, h, style_used = art.generate_svg(
                str(data.get("prompt", ""))[:120], str(data.get("style", "auto")),
                str(data.get("size", "square")),
                int(data["seed"]) if str(data.get("seed", "")).isdigit() else None)
            self.send_json({"svg": svg, "width": w, "height": h, "style": style_used,
                            "note": "Art/poster generator (gradient shapes), not AI photo generation."})
            return

        # ----- public API (key required) -----
        if self.path == "/api/generate":
            data = self.read_json()
            key_record = self.require_api_key(data.get("api_key"))
            if not key_record:
                return
            message = str(data.get("message", ""))[:1000].strip()
            if not message:
                self.send_json({"error": "message is required"}, 400)
                return
            text, err, in_tok, out_tok = generate_reply(
                message, data.get("history", []),
                temperature=float(data.get("temperature", 0.3)),
                profile_name=data.get("profile_name") or data.get("name"))
            if not err:
                api_admin.record_usage(key_record["id"], in_tok, out_tok)
            if err:
                self.send_json({"error": "server busy, please retry"}, 429)
            else:
                self.send_json({"reply": text, "model": "auraltyx-ai-100m", "detected_name": extract_name(message)})
            return
        if self.path == "/api/image":
            key_record = self.require_api_key()
            if not key_record:
                return
            data = self.read_json()
            prompt = str(data.get("prompt", ""))[:120].strip()
            if not prompt:
                self.send_json({"error": "prompt is required"}, 400)
                return
            svg, w, h, style_used = art.generate_svg(
                prompt, str(data.get("style", "auto")), str(data.get("size", "square")),
                int(data["seed"]) if str(data.get("seed", "")).isdigit() else None)
            api_admin.record_usage(key_record["id"], len(prompt.split()), 0)
            self.send_json({"svg": svg, "format": "svg", "width": w, "height": h,
                            "style": style_used, "model": "auraltyx-ai-100m-art",
                            "note": "Art/poster generator (gradient shapes), not AI photo generation."})
            return
        if self.path == "/v1/chat/completions":
            key_record = self.require_api_key()
            if not key_record:
                return
            data = self.read_json()
            messages = data.get("messages", [])
            history, message = [], ""
            for msg in messages:
                role, content = msg.get("role"), str(msg.get("content", ""))
                if role == "user":
                    if message:
                        history.append({"role": "user", "text": message})
                    message = content
                elif role == "assistant":
                    history.append({"role": "assistant", "text": content})
            if not message.strip():
                self.send_json({"error": {"message": "messages with a user role are required",
                                          "type": "invalid_request_error"}}, 400)
                return
            max_tokens = max(1, min(int(data.get("max_tokens", 110)), 220))
            text, err, in_tok, out_tok = generate_reply(
                message[:1000], history, profile_name=data.get('profile_name') or data.get('name'),
                temperature=float(data.get("temperature", 0.3)), max_new=max_tokens)
            if not err:
                api_admin.record_usage(key_record["id"], in_tok, out_tok)
            if err:
                self.send_json({"error": {"message": "server busy, please retry",
                                          "type": "rate_limit_error"}}, 429)
                return
            self.send_json({
                "id": "chatcmpl-auraltyx",
                "object": "chat.completion",
                "created": int(time.time()),
                "model": "auraltyx-ai-100m",
                "choices": [{"index": 0,
                             "message": {"role": "assistant", "content": text},
                             "finish_reason": "stop"}],
                "usage": {"prompt_tokens": in_tok, "completion_tokens": out_tok, "total_tokens": in_tok + out_tok},
            })
            return

        self.send_json({"error": "not found"}, 404)

    def handle_chat_stream(self):
        data = self.read_json()
        message = str(data.get("message", ""))[:500].strip()
        history = data.get("history", [])
        profile_name = data.get("profile_name") or data.get("name")
        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

        def send(obj):
            self.wfile.write((json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8"))
            self.wfile.flush()

        if not message:
            send({"delta": "Please write a question first."}); send({"done": True}); return
        refusal = (blocked_reply(message) or clock_reply(message)
                   or identity_reply(message, profile_name))
        if refusal:
            send({"delta": refusal})
            send({"done": True, "detected_name": extract_name(message)})
            return
        with queue_lock:
            busy = queue_state["waiting"] >= MAX_QUEUE
            if not busy:
                queue_state["waiting"] += 1
        if busy:
            send({"delta": "I am busy answering other requests. Please try again in a moment."})
            send({"done": True}); return
        try:
            if not gen_lock.acquire(timeout=180):
                send({"delta": "I am busy answering other requests. Please try again in a moment."})
                send({"done": True}); return
            try:
                ids = tokenizer.encode(build_prompt(message, history, profile_name))
                out = model.generate(ids, max_new=110, temperature=0.3, top_p=0.9)
                text = clean_output(tokenizer.decode(out))
                if looks_like_identity(text):
                    out = model.generate(ids, max_new=110, temperature=0.8,
                                         top_p=0.95, seed=int(time.time()) % 100000)
                    text = clean_output(tokenizer.decode(out))
                if looks_like_identity(text) or not text:
                    bangla = any("\u0980" <= ch <= "\u09ff" for ch in message)
                    text = ("এটা নিয়ে আমি এখনো নিশ্চিত নই। আরেকটু সহজ করে জিজ্ঞেস করো।"
                            if bangla else
                            "I am not sure about that yet. Please ask in a simpler way.")
                words = text.split(" ")
                for i in range(0, len(words), 3):
                    send({"delta": " ".join(words[i:i + 3]) + (" " if i + 3 < len(words) else "")})
            finally:
                gen_lock.release()
        except Exception as exc:
            send({"delta": f" Sorry, an error happened: {exc}"})
        finally:
            with queue_lock:
                queue_state["waiting"] -= 1
        send({"done": True})


def main():
    port = 8765
    while True:
        try:
            host = "0.0.0.0" if LAN_MODE else "127.0.0.1"
            server = ThreadingHTTPServer((host, port), Handler)
            break
        except OSError:
            port += 1
            if port > 8800:
                print("Could not find a free port. Please close other apps and try again.")
                sys.exit(1)
    url = f"http://127.0.0.1:{port}/"
    print(f"Auraltyx AI 100M is running at {url}")
    print(f"Admin panel: {url}admin")
    if LAN_MODE:
        ip = lan_ip()
        if ip:
            print(f"LAN mode ON: phone on the same Wi-Fi can use http://{ip}:{port} with an API key.")
            print("Admin panel stays on this computer only. Use LAN mode only on your own trusted Wi-Fi.")
            print("Never port-forward this directly to the internet.")
    print("Keep this window open while you chat. Close it to stop.")
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()
