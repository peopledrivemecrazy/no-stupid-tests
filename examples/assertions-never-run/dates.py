def parse_date(text):
    year, month, day = (int(part) for part in text.split("-"))
    if not 1 <= month <= 12:
        raise ValueError(f"month out of range: {month}")
    return (year, month, day)
