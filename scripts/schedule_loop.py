"""
Sketch of a scheduler loop that would poll reminders and send notifications.
Purposely not wired to Telegram here.
"""
from __future__ import annotations

import time
from datetime import datetime, timezone
from pathlib import Path

from bot.storage import Storage


def now_utc():
    return datetime.now(timezone.utc)


def main():
    st = Storage(Path("data/reminders.json"))
    while True:
        n = now_utc()
        ready = []
        for r in st.all():
            try:
                if r.when_dt() <= n:
                    ready.append(r)
            except Exception:
                pass
        # In real bot, send messages. For now, just print ids.
        if ready:
            print("ready:", [r.id for r in ready])
        time.sleep(5)


if __name__ == "__main__":
    main()

