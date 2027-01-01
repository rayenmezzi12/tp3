from app import addition


def test_addition_positive_numbers():
    assert addition(2, 3) == 5


def test_addition_with_negative_number():
    assert addition(-2, 5) == 3
