"""
VoidAI v2 — Config & persistent settings (JSON-backed)
"""

import json, os

CONFIG_FILE = "void_config.json"

# ── Hard-coded bot token (set via /admin) ─────────────────────────────────────
BOT_TOKEN = "8613601784:AAGCLMoMf2o74nwlrBjyyJub2WmcVZFcp5M"

# ── Default config structure ──────────────────────────────────────────────────
_DEFAULTS = {
    "admin_ids": [],           # Telegram user IDs with admin rights

    # API keys — lists allow round-robin rotation
    "gemini_keys": [],
    "grok_keys":   [],
    "mistral_keys":[],

    # Global usage limits (per hour)
    "limits": {
        "lite":  {"messages": 200, "images": 5,  "searches": 30},
        "flash": {"messages": 80,  "images": 5,  "searches": 30},
        "pro":   {"messages": 40,  "images": 5,  "searches": 30},
    },

    # Per-user overrides  {user_id: multiplier}
    "user_limit_multipliers": {},

    # Banned users  [user_id, ...]
    "banned_users": [],

    # Group-level limit multiplier  {chat_id: multiplier}
    "group_multipliers": {},
}


def _load() -> dict:
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            data = json.load(f)
        # merge missing keys
        for k, v in _DEFAULTS.items():
            if k not in data:
                data[k] = v
        return data
    return dict(_DEFAULTS)


def _save(cfg: dict):
    with open(CONFIG_FILE, "w") as f:
        json.dump(cfg, f, indent=2)


def get_config() -> dict:
    return _load()


def save_config(cfg: dict):
    _save(cfg)


def get_admin_ids():
    return _load()["admin_ids"]


def is_admin(user_id: int) -> bool:
    return user_id in get_admin_ids()


def is_banned(user_id: int) -> bool:
    return user_id in _load()["banned_users"]
