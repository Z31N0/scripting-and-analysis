from camel import camel_to_snake

def test_camel_to_snake():
    assert camel_to_snake("camelCaseNotation") == "camel_case_notation"
