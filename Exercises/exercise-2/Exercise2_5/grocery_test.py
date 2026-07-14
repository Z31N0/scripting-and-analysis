from grocery import grocery_list, items

def test_add_single_item():
    items.clear()  # Reset the items dictionary before the test
    grocery_list('Apple')
    assert 'APPLE' in items
    assert items['APPLE'] == 1

def test_add_same_item_multiple_times():
    items.clear()  # Reset the items dictionary before the test
    grocery_list('Apple')
    grocery_list('Apple')
    assert items['APPLE'] == 2

test_add_single_item()
test_add_same_item_multiple_times()

