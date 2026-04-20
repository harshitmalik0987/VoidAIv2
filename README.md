# VoidAI v2 — Setup Guide

## 1. Install dependencies
```bash
pip install -r requirements.txt
```

## 2. Add your admin Telegram ID
Edit `void_config.json` (auto-created on first run) and add your Telegram user ID:
```json
{
  "admin_ids": [YOUR_TELEGRAM_USER_ID]
}
```
Or send `/addadmin YOUR_ID` from the bot after first start if you hardcode your ID.

## 3. Start the bot
```bash
python bot.py
```

## 4. Add API Keys (via Telegram)
As admin, send these commands in the bot chat:
```
/addkey gemini AIza...your_key_here
/addkey grok xai-...your_key_here
/addkey mistral ...your_key_here
```
Messages are auto-deleted to keep keys private.

## 5. Access Admin Panel
Send `/admin` in the bot.

---

## Model Overview

| Model | Description | Web Search | Image AI |
|-------|-------------|------------|----------|
| ⚡ Void Lite | Fast Q&A from AI knowledge | ❌ | ✅ |
| 🔥 Void Flash | Gemini 2.0 Flash powered | ❌ | ✅ |
| 🚀 Void Pro | Web-augmented every reply | ✅ Auto | ✅ + Web |

## Commands Reference

| Command | Description |
|---------|-------------|
| `/start` | Welcome screen |
| `/switch` | Change AI model |
| `/new` | Clear chat history |
| `/web <query>` | Web search (raw, no AI) |
| `/summarize` | Summarize a replied message |
| `/voicereply` | Toggle/configure voice replies |
| `/help` | Full help guide |
| `/admin` | Admin panel (admin only) |
| `/ban <id>` | Ban/unban user (admin) |
| `/limit <mult>` | Set global limit multiplier |
| `/limit <id> <mult>` | Per-user limit |
| `/stats` | Usage stats (admin) |
| `/addkey <provider> <key>` | Add API key (admin) |

## API Key Rotation Logic
```
Gemini Flash → Gemini Flash (key 2) → ... → Gemini 2.0 Flash-Lite
→ Gemini 1.5 Flash → Gemini 1.5 Flash-8B
→ Grok (all keys) → Mistral (all keys)
→ "All providers unavailable" message
```

## Rate Limits (per hour, default)

| Action | Lite | Flash | Pro |
|--------|------|-------|-----|
| Messages | 200 | 80 | 40 |
| Images | 5 | 5 | 5 |
| Searches | 30 | 30 | 30 |

Use `/limit 2` to double all limits globally.
Use `/limit 123456789 3` to give user 3x their limits.
