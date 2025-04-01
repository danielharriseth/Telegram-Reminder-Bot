from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Parsed:
    text: str
    when: datetime
    repeat: Optional[str] = None


def parse_add(cmd: str, now: Optional[datetime] = None) -> Parsed:
    # very naive parser, supports: "in 10m <text>", "at 2025-05-01 14:21 <text>"
    now = now or datetime.now()
    s = cmd.strip()
    lower = s.lower()
    if lower.startswith("in "):
        # e.g., in 10m drink water
        # supports m/min, h/hour, d/day
        try:
            rest = s[3:]
            qty = "";
            unit = ""
            i = 0
            while i < len(rest) and rest[i].isdigit():
                qty += rest[i]; i += 1
            while i < len(rest) and rest[i].isspace():
                i += 1
            while i < len(rest) and rest[i].isalpha():
                unit += rest[i]; i += 1
            while i < len(rest) and rest[i].isspace():
                i += 1
            text = rest[i:].strip()
            n = int(qty)
            unit = unit.lower()
            from datetime import timedelta
            if unit.startswith("m"):
                dt = now + timedelta(minutes=n)
            elif unit.startswith("h"):
                dt = now + timedelta(hours=n)
            elif unit.startswith("d"):
                dt = now + timedelta(days=n)
            else:
                raise ValueError("unknown unit")
            return Parsed(text=text, when=dt)
        except Exception as e:
            raise ValueError("could not parse 'in' format") from e
    if lower.startswith("at "):
        # e.g., at 2025-05-01 14:21 drink water
        rest = s[3:]
        try:
            ts, text = rest.split(" ", 1)
            # allow date or date+time
            if len(ts) == 10:
                dt = datetime.strptime(ts + " 09:00", "%Y-%m-%d %H:%M")
            else:
                dt = datetime.strptime(ts, "%Y-%m-%d %H:%M")
            return Parsed(text=text.strip(), when=dt)
        except Exception as e:
            raise ValueError("could not parse 'at' format") from e
    raise ValueError("unsupported command format")

