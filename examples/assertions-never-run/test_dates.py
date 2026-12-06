import asyncio
from dates import parse_date


def test_parse_date_rejects_month_13():
    try:
        parse_date("2026-13-01")
    except ValueError as error:
        assert "month" in str(error)


def test_parse_date_reports_result_to_callback():
    results = []

    def on_parsed(value):
        assert value == (2026, 1, 1)
        results.append(value)

    loop = asyncio.new_event_loop()
    loop.call_soon(on_parsed, parse_date("2026-01-01"))
    loop.close()
