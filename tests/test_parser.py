from price_tracker.parser import extract_price


def test_extract_price_with_spaces_and_comma():
    assert extract_price("1 299,00 ₽") == 1299.0


def test_extract_price_plain_integer():
    assert extract_price("500") == 500.0


def test_extract_price_empty_returns_none():
    assert extract_price("") is None


def test_extract_price_no_digits_returns_none():
    assert extract_price("нет в наличии") is None
