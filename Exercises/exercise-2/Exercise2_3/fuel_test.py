from fuel import fuel
def fuel_test():
    assert fuel("5/20") == "25%"
    assert fuel("1/100") == "E"
    assert fuel("1/6") == "17%"
    assert fuel("99/100") == "F"
    assert fuel("2 / 0") == "Division by zero is not allowed"

fuel_test()