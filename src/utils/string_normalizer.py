import json
import re
from typing import Any, Optional

# Slack caps: ~40k per message, but text objects (e.g., Section block) are 3k.
SLACK_MESSAGE_SOFT_LIMIT = 38000
SLACK_BLOCK_TEXT_LIMIT = 3000

def to_slack_text(
        value: Any,
        *,
        empty_placeholder: str = "(no content)",
        max_len: Optional[int] = SLACK_MESSAGE_SOFT_LIMIT,
) -> str:
    """
    1) Ensure we have a string:
       - str(value) if possible
       - else best-effort JSON
       - else say we couldn't respond
    2) Convert that string from "generic Markdown-ish" to Slack mrkdwn.
    3) Escape &, <, > outside code fences and inline code.
    4) Optionally truncate to 'max_len' to avoid Slack truncation.
    """

    s = _stringify(value, empty_placeholder=empty_placeholder)
    if s is None:
        return "Sorry — I couldn't produce a response for this request."

    out = clean_markdown_to_slack(s)

    if max_len is not None and len(out) > max_len:
        allow = max_len - len("\n… (truncated)")
        out = (out[:allow] if allow > 0 else out[:max_len]) + "\n… (truncated)"

        # If we cut inside a fenced block, try to close it
        if out.count("```") % 2 == 1:
            out += "\n```"

    return out


def _stringify(value: Any, *, empty_placeholder: str) -> str | None:
    # Already a string?
    if isinstance(value, str):
        txt = value.strip("\x00")
        return txt if txt.strip() else empty_placeholder

    # Bytes-like → UTF-8 (replace errors)
    if isinstance(value, (bytes, bytearray)):
        try:
            txt = value.decode("utf-8", errors="replace")
            return txt if txt.strip() else empty_placeholder
        except Exception:
            pass

    # Simple str() first — cheapest & most reliable
    try:
        txt = str(value)
        if txt and not txt.isspace():
            return txt
    except Exception:
        pass

    # Try JSON as a fallback
    try:
        txt = json.dumps(value, ensure_ascii=False, default=str, indent=2)
        return f"```json\n{txt}\n```"
    except Exception:
        return None


def clean_markdown_to_slack(text: str) -> str:
    """
    Lightweight Markdown-ish → Slack mrkdwn converter:
      - Preserve code blocks/inline code.
      - Escape &, <, > outside code.
      - [text](url) → <url|text>
      - **bold** → *bold*
      - *italic* → _italic_  (only when it's a surrounding pair)
      - ~~strike~~ → ~strike~
      - Leading list markers '-'/'*' → '• '
    """

    # Split by fenced code blocks to avoid touching content inside them.
    # Keep the fences when joining.
    parts = text.split("```")
    for i in range(len(parts)):
        if i % 2 == 1:
            # Inside a code fence: leave untouched
            continue

        chunk = parts[i]

        # Escape &, <, > outside code (Slack parsing). See mrkdwn docs.
        chunk = chunk.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

        # Convert markdown links [label](url) -> <url|label>
        chunk = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<\2|\1>", chunk)

        # **bold** -> *bold* (use placeholder to avoid italic regex interference)
        chunk = re.sub(r"\*\*([^*]+)\*\*", r"§BOLD§\1§/BOLD§", chunk)
        chunk = re.sub(r"__([^_]+)__", r"§BOLD§\1§/BOLD§", chunk)

        # *italic* -> _italic_
        chunk = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"_\1_", chunk)

        # Restore bold placeholders
        chunk = chunk.replace("§BOLD§", "*").replace("§/BOLD§", "*")

        # ~~strike~~ -> ~strike~
        chunk = re.sub(r"~~([^~]+)~~", r"~\1~", chunk)

        # Normalize list bullets at line start
        chunk = re.sub(r"^(?:\s*[-*]\s+)", "• ", chunk, flags=re.MULTILINE)

        parts[i] = chunk

    out = "```".join(parts)
    return out