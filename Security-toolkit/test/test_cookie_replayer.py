import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from cookie_replay import validate_url, get_input

def test_validate_url_valid():
    assert validate_url("https://example.com") is True
    assert validate_url("http://example.com") is True

def test_validate_url_invalid_scheme():
    assert validate_url("ftp://example.com") is False
    assert validate_url("file:///etc/passwd") is False

def test_validate_url_missing_scheme():
    assert validate_url("example.com") is False

def test_validate_url_empty():
    assert validate_url("") is False