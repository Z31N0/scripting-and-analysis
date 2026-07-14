from interpreter import calculator
def test_calculation():
    assert calculator("5 + 2") == "7.0"
    assert calculator("6 - 1") == "5.0"
    assert calculator("1 - 6") == "-5.0"
    assert calculator("3 / 2") == "1.5"
    assert calculator("2 / 0") == "Division by zero is not allowed"
    assert calculator("2 * 10") == "20.0"
test_calculation()