from sr_packs.formatters import (
    format_currency,
    title_case,
    format_datetime
)
from datetime import datetime

def test_currency():
    assert format_currency(1000) == "$1,000.00"

def test_format_datetime():
    dt = datetime(2023, 1, 1, 12, 0, 0)
    assert format_datetime(dt) == "2023-01-01 12:00:00"

def test_title_case():
    assert title_case("hello world") == "Hello World"


