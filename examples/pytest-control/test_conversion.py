import pytest

from conversion import parse_quantity


def test_rejects_a_word_with_a_quantity_error():
    with pytest.raises(ValueError, match="^quantity must be an integer$"):
        parse_quantity("ten")
