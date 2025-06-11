# Telegram Reminder Bot

A simple personal Telegram bot to schedule one-off reminders.

Features (work-in-progress):
- Add reminders with simple syntax (date/time + text)
- List upcoming reminders
- Delete reminders by id
- Lightweight JSON storage (no DB)

This is a solo learning project; code evolves in small steps.

## Quick Notes
- Language: Python 3.10+
- No running or deployment in this repo; just code.

## Commands (dev CLI)
- `add`: `./scripts/cli.py add "in 15m stretch"`
- `list`: `./scripts/cli.py list`
- `del`: `./scripts/cli.py del 1`
