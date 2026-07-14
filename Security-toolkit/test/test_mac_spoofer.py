import sys
import os
import unittest
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from mac_spoofing import generate_random_mac, is_valid_mac

def test_generate_random_mac_format():
    mac = generate_random_mac()
    assert isinstance(mac, str)
    assert len(mac.split(":")) == 6
    assert mac.startswith("02")
    assert is_valid_mac(mac)

def test_is_valid_mac_true():
    mac = "02:1A:2B:3C:4D:5E"
    assert is_valid_mac(mac)

def test_is_valid_mac_false():
    assert not is_valid_mac("00:00:00:00:00:00")
    assert not is_valid_mac("invalid:mac:address")
    assert not is_valid_mac("0A:1B:2C:3D:4E:5F")