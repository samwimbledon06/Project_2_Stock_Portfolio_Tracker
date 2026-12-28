from validators import convert_valid_input_to_float, validate_ticker_input, validate_date_input # This imports the functions from the validators.py file that are being tested in this test file.

def test_valid_price_converts_to_float():
    assert convert_valid_input_to_float("12.50") == 12.50 # Check if the input string "12.50" is correctly converted to float 12.50

def test_letters_are_rejected():
    assert convert_valid_input_to_float("abc") is None # Check if the input string "abc" is correctly rejected and returns None

def test_empty_string_is_rejected():
    assert convert_valid_input_to_float("") is None # Check if an empty string input is correctly rejected and returns None

def test_negative_price_is_rejected():
    assert convert_valid_input_to_float("-5") is None # Check if the negative input string "-5" is correctly rejected and returns None

def test_zero_price_is_rejected():
    assert convert_valid_input_to_float("0") is None # Check if the input string "0" is correctly rejected and returns None

def test_nan_is_rejected():
    assert convert_valid_input_to_float("nan") is None # Check if the input string "nan" is correctly rejected and returns None

def test_inf_is_rejected():
    assert convert_valid_input_to_float("inf") is None # Check if the input string "inf" is correctly rejected and returns None
