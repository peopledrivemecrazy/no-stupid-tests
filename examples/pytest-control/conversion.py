def parse_quantity(value: str) -> int:
    try:
        return int(value)
    except ValueError as error:
        raise ValueError("quantity must be an integer") from error
