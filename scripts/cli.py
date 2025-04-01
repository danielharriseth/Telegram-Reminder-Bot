#!/usr/bin/env python3
from __future__ import annotations

import argparse

from bot.bot import ReminderBot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["add", "list", "del"]) 
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    args = ap.parse_args()

    bot = ReminderBot()
    if args.command == "add":
        text = " ".join(args.rest).strip()
        print(bot.cmd_add(chat_id=1, args=text))
    elif args.command == "list":
        print(bot.cmd_list(chat_id=1))
    elif args.command == "del":
        rid = int(args.rest[0]) if args.rest else 0
        print(bot.cmd_delete(chat_id=1, rid=rid))


if __name__ == "__main__":
    main()

