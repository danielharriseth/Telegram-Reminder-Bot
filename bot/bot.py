from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path

from .parser import parse_add
from .storage import Storage


def iso(dt: datetime) -> str:
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%S%z")


class ReminderBot:
    def __init__(self, data_path: str | os.PathLike = "data/reminders.json"):
        self.storage = Storage(Path(data_path))

    def cmd_add(self, chat_id: int, args: str) -> str:
        parsed = parse_add(args)
        rem = self.storage.add(chat_id=chat_id, text=parsed.text, when=iso(parsed.when))
        return f"ok, reminder #{rem.id} at {parsed.when}"

    def cmd_list(self, chat_id: int) -> str:
        items = [r for r in self.storage.all() if r.chat_id == chat_id]
        if not items:
            return "(no reminders)"
        items.sort(key=lambda r: r.when)
        lines = [f"#{r.id} {r.when} — {r.text}" for r in items]
        return "\n".join(lines)

    def cmd_delete(self, chat_id: int, rid: int) -> str:
        # chat scoping intentionally skipped for simplicity
        ok = self.storage.delete(rid)
        return "deleted" if ok else "not found"
