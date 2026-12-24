# Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com
# Website: https://rakibhasanrimon.wordpress.com/
# Private educational licence - see LICENSE. Do not remove this credit.
"""Admin panel + API key store for Auraltyx AI 100M.

Security notes:
- The admin password is never stored in plain text. Only a salted
  PBKDF2-HMAC-SHA256 hash ships with the package; changing the password
  in the panel writes a new hash to data/admin.json on this computer.
- API keys are shown once at creation. Only their SHA-256 hashes are
  stored in data/api_keys.json (created at runtime, not shipped).
"""
import hashlib, hmac, json, os, secrets, time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE, "data")

# Default admin password hash (salted PBKDF2). Plain text is not stored.
_DEFAULT_SALT = ""
_DEFAULT_HASH = ""
_ITERATIONS = 200_000

_sessions = {}  # token -> expiry time


def _hash_password(password, salt_hex):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), _ITERATIONS
    ).hex()


def _admin_record():
    path = os.path.join(DATA_DIR, "admin.json")
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                rec = json.load(f)
            if rec.get("salt") and rec.get("hash"):
                return rec
        except Exception:
            pass
    return {"salt": _DEFAULT_SALT, "hash": _DEFAULT_HASH}


def check_admin_password(password):
    rec = _admin_record()
    return hmac.compare_digest(_hash_password(password, rec["salt"]), rec["hash"])


def change_admin_password(current, new):
    if not check_admin_password(current):
        return False, "Current password is wrong."
    if len(new) < 8:
        return False, "New password must be at least 8 characters."
    os.makedirs(DATA_DIR, exist_ok=True)
    salt = secrets.token_hex(16)
    rec = {"salt": salt, "hash": _hash_password(new, salt)}
    with open(os.path.join(DATA_DIR, "admin.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f)
    _sessions.clear()
    return True, "Password changed. Please log in again."


def create_session():
    token = secrets.token_urlsafe(32)
    _sessions[token] = time.time() + 12 * 3600
    return token


def valid_session(token):
    if not token:
        return False
    expiry = _sessions.get(token)
    if expiry is None or expiry < time.time():
        _sessions.pop(token, None)
        return False
    return True


def drop_session(token):
    _sessions.pop(token, None)


# ---------------- API keys ----------------

def _keys_path():
    return os.path.join(DATA_DIR, "api_keys.json")


def load_keys():
    path = _keys_path()
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_keys(keys):
    os.makedirs(DATA_DIR, exist_ok=True)
    tmp = _keys_path() + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(keys, f, indent=1)
    os.replace(tmp, _keys_path())


def create_key(name):
    plain = "aur_" + secrets.token_urlsafe(32)
    record = {
        "id": secrets.token_hex(6),
        "name": (name or "Unnamed key")[:60],
        "hash": hashlib.sha256(plain.encode()).hexdigest(),
        "masked": plain[:8] + "..." + plain[-4:],
        "created": time.strftime("%Y-%m-%d %H:%M"),
        "usage": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "last_used": None,
        "daily": {},
        "revoked": False,
    }
    keys = load_keys()
    keys.append(record)
    save_keys(keys)
    return plain, record


def revoke_key(key_id):
    keys = load_keys()
    found = False
    for k in keys:
        if k["id"] == key_id:
            k["revoked"] = True
            found = True
    if found:
        save_keys(keys)
    return found


def delete_key(key_id):
    keys = load_keys()
    new_keys = [k for k in keys if k["id"] != key_id]
    if len(new_keys) != len(keys):
        save_keys(new_keys)
        return True
    return False


def public_keys():
    today = time.strftime("%Y-%m-%d")
    out = []
    for rec in load_keys():
        item = {k: v for k, v in rec.items() if k != "hash"}
        item.setdefault("input_tokens", 0)
        item.setdefault("output_tokens", 0)
        item.setdefault("last_used", None)
        day = (rec.get("daily") or {}).get(today, {})
        item["today_requests"] = day.get("requests", 0)
        item["today_tokens"] = day.get("input_tokens", 0) + day.get("output_tokens", 0)
        out.append(item)
    return out


def usage_totals():
    today = time.strftime("%Y-%m-%d")
    keys = load_keys()
    totals = {"keys": len(keys), "active_keys": sum(1 for k in keys if not k.get("revoked")),
              "requests": 0, "input_tokens": 0, "output_tokens": 0,
              "today_requests": 0, "today_tokens": 0}
    for rec in keys:
        totals["requests"] += rec.get("usage", 0)
        totals["input_tokens"] += rec.get("input_tokens", 0)
        totals["output_tokens"] += rec.get("output_tokens", 0)
        day = (rec.get("daily") or {}).get(today, {})
        totals["today_requests"] += day.get("requests", 0)
        totals["today_tokens"] += day.get("input_tokens", 0) + day.get("output_tokens", 0)
    return totals


def record_usage(key_id, input_tokens, output_tokens):
    """Add token counts for one finished API request (persisted locally)."""
    keys = load_keys()
    today = time.strftime("%Y-%m-%d")
    for rec in keys:
        if rec["id"] == key_id:
            rec["input_tokens"] = rec.get("input_tokens", 0) + int(input_tokens)
            rec["output_tokens"] = rec.get("output_tokens", 0) + int(output_tokens)
            rec["last_used"] = time.strftime("%Y-%m-%d %H:%M")
            daily = rec.setdefault("daily", {})
            day = daily.setdefault(today, {"requests": 0, "input_tokens": 0, "output_tokens": 0})
            day["requests"] += 1
            day["input_tokens"] += int(input_tokens)
            day["output_tokens"] += int(output_tokens)
            # keep only the last 31 days
            for old in sorted(daily)[:-31]:
                del daily[old]
            save_keys(keys)
            return True
    return False


def authenticate_key(plain):
    """Return the key record if valid (and count usage), else None."""
    if not plain:
        return None
    digest = hashlib.sha256(plain.encode()).hexdigest()
    keys = load_keys()
    for rec in keys:
        if not rec.get("revoked") and hmac.compare_digest(rec["hash"], digest):
            rec["usage"] = rec.get("usage", 0) + 1
            save_keys(keys)
            return rec
    return None
