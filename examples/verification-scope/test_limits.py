from limits import within_limit


def test_accepts_the_exact_limit():
    assert within_limit(10) is True


def test_rejects_one_over_the_limit():
    assert within_limit(11) is False
