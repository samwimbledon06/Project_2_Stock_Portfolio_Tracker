import pytest

from holding import Holding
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


def test_ticker_is_capitalised():
    assert validate_ticker_input("aapl") == "AAPL" # Check if the input string "aapl" is correctly capitalised to "AAPL"

def test_full_stop_in_ticker_is_accepted():
    assert validate_ticker_input("GOOGL.L") == "GOOGL.L" # Check if the input string "GOOGL.L" is correctly accepted and returned as "GOOGL.L"

def test_numeric_ticker_is_rejected():
    assert validate_ticker_input("123") is None # Check if the input string "123" is correctly rejected and returns None

def test_blank_ticker_is_rejected():
    assert validate_ticker_input("") is None # Check if an empty string input is correctly rejected and returns None    

def test_too_long_ticker_is_rejected():
    assert validate_ticker_input("TOOLONG1") is None # Check if the input string "TOOLONG1" is correctly rejected and returns None

def test_too_long_character_only_ticker_is_rejected():
    assert validate_ticker_input("ABCDEFGH") is None # Check if the input string "ABCDEFGH" is correctly rejected and returns None

def test_only_special_characters_ticker_is_rejected():
    assert validate_ticker_input(".-") is None # Check if the input string ".-" is correctly rejected and returns None

def test_lowercase_ticker_with_leading_trailing_spaces_is_stripped_and_capitalized():
    assert validate_ticker_input("  aapl  ") == "AAPL" # Check if the input string "  aapl  " with leading and trailing spaces is correctly accepted and returned as "AAPL"

def test_None_ticker_is_rejected():
    assert validate_ticker_input(None) is None # Check if the input None is correctly rejected and returns None

def test_valid_date_is_accepted():
    assert validate_date_input("2026-10-08") == "2026-10-08" # Check if the input string "2026-10-08" is correctly accepted and returned as "2026-10-08"

def test_impossible_date_is_rejected():
    assert validate_date_input("2026-02-30") is None # Check if the input string "2026-02-30" is correctly rejected and returns None

def test_malformed_date_is_rejected():
    assert validate_date_input("2-26-02-30") is None # Check if the input string "2-26-02-30" is correctly rejected and returns None

def test_date_is_normalised():
    assert validate_date_input("2026-1-5") == "2026-01-05" # Check if the input string "2026-1-5" is correctly normalised and returned as "2026-01-05"

def test_future_date_is_rejected():
    assert validate_date_input("2099-01-01") is None # Check if the input string "2099-01-01" is correctly rejected and returns None

def test_none_date_is_rejected():
    assert validate_date_input(None) is None # Check if the input None is correctly rejected and returns None

def test_blank_date_is_rejected():
    assert validate_date_input("") is None # Check if an empty string input is correctly rejected and returns None

def test_date_too_far_back_is_rejected():
    assert validate_date_input("1800-01-01") is None # Check if the input string "1800-01-01" is correctly rejected and returns None