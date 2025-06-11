from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import List, Optional

ISO = "%Y-%m-%dT%H:%M:%S%z"


@dataclass
class Reminder:
    id: int
    chat_id: int
    text: str
    when: str  # ISO8601 with timezone
    repeat: Optional[str] = None  # e.g. 'daily', 'weekly'

    def when_dt(self) -> datetime:
        return datetime.strptime(self.when, ISO)


class Storage:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write({"last_id": 0, "reminders": []})

    def _read(self) -> dict:
        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: dict) -> None:
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        with tmp.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        tmp.replace(self.path)

    def all(self) -> List[Reminder]:
        data = self._read()
        return [Reminder(**r) for r in data.get("reminders", [])]

    def add(self, chat_id: int, text: str, when: str, repeat: Optional[str] = None) -> Reminder:
        data = self._read()
        rid = int(data.get("last_id", 0)) + 1
        rem = Reminder(id=rid, chat_id=chat_id, text=text, when=when, repeat=repeat)
        data["last_id"] = rid
        items = data.get("reminders", [])
        items.append(asdict(rem))
        data["reminders"] = items
        self._write(data)
        return rem

    def delete(self, rid: int) -> bool:
        data = self._read()
        items = data.get("reminders", [])
        new_items = [r for r in items if int(r.get("id", 0)) != int(rid)]
        changed = len(new_items) != len(items)
        if changed:
            data["reminders"] = new_items
            self._write(data)
        return changed

    def get(self, rid: int) -> Optional[Reminder]:
        for r in self.all():
            if r.id == rid:
                return r
        return None
