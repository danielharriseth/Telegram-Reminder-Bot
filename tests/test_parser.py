from datetime import datetime

from bot.parser import parse_add


def test_parse_in_minutes():
    base = datetime(2025, 5, 1, 12, 0)
    p = parse_add("in 10m stretch", now=base)
    assert p.text == "stretch"
    assert (p.when - base).seconds == 600


def test_parse_at_datetime():
    p = parse_add("at 2025-05-01 14:21 drink water")
    assert p.text == "drink water"
    assert p.when.year == 2025 and p.when.month == 5

