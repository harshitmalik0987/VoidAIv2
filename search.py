"""
VoidAI v2 — Web search (DuckDuckGo, no API key needed)
"""

import logging
from duckduckgo_search import DDGS

logger = logging.getLogger(__name__)

MAX_RESULTS = 5


def web_search(query: str, max_results: int = MAX_RESULTS) -> list[dict]:
    """Return list of {title, href, body} dicts."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return results
    except Exception as e:
        logger.warning("DuckDuckGo search error: %s", e)
        return []


def format_search_results(results: list[dict]) -> str:
    """Plain summary for AI context (token-efficient)."""
    if not results:
        return "No results found."
    lines = []
    for i, r in enumerate(results, 1):
        lines.append(f"{i}. {r.get('title','')}: {r.get('body','')[:300]}")
    return "\n".join(lines)


def format_search_for_user(query: str, results: list[dict]) -> str:
    """Pretty-printed result for /web command (no AI)."""
    if not results:
        return f"🔍 *No results found for:* `{query}`"

    lines = [f"🌐 *Web Results for:* `{query}`\n"]
    for i, r in enumerate(results, 1):
        title = r.get("title", "Untitled")
        body  = r.get("body", "")[:250]
        url   = r.get("href", "")
        lines.append(
            f"{'🥇' if i==1 else '🔹'} *{i}. {title}*\n"
            f"_{body}_\n"
            f"🔗 [Open link]({url})\n"
        )
    lines.append("—\n_Powered by VoidAI v2_ 🚀")
    return "\n".join(lines)
