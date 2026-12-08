#!/usr/bin/env python3
"""List the user's own messages in a Claude Code transcript, in order, with local times.

Usage: python3 messages.py TRANSCRIPT.jsonl [WIDTH]
       python3 messages.py ~/.claude/projects/<project-dir>/   (picks the newest transcript)

Leaves out tool results, background-task notifications, system reminders, slash-command
echoes and interruptions, so what remains is what the user typed. Each line is
"number  MM-DD HH:MM  text", the text cut to WIDTH characters (default 100).
Other clients keep transcripts in other formats; for them, read the conversation as shown.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

SKIP_PREFIXES = ("<task-notification>", "<command-", "<local-command", "[Request interrupted")


def transcript(arg):
    path = Path(arg).expanduser()
    if path.is_dir():
        files = sorted(path.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
        if not files:
            sys.exit(f"no .jsonl transcript in {path}")
        return files[-1]
    return path


def text_of(content):
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""
    if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in content):
        return ""
    parts = [x.get("text", "") for x in content if isinstance(x, dict) and x.get("type") == "text"]
    if any(isinstance(x, dict) and x.get("type") == "image" for x in content):
        parts.append("[image]")
    return " ".join(parts)


def main(argv):
    if not argv:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    width = int(argv[1]) if len(argv) > 1 else 100
    seen, n = set(), 0
    for line in transcript(argv[0]).open(encoding="utf-8"):
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isCompactSummary"):
            continue
        text = text_of(entry.get("message", {}).get("content"))
        text = re.sub(r"<system-reminder>.*?</system-reminder>", "", text, flags=re.S)
        text = re.sub(r"<!--.*?-->", "", text, flags=re.S).strip()
        if not text or text.startswith(SKIP_PREFIXES) or "This session is being continued" in text:
            continue
        stamp = entry.get("timestamp", "")
        key = (stamp[:16], text[:40])
        if key in seen:
            continue
        seen.add(key)
        n += 1
        try:
            when = datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone().strftime("%m-%d %H:%M")
        except ValueError:
            when = "?"
        flat = " ".join(text.split())
        print(f"{n:3d}  {when}  {flat[:width]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
