import pytest
from unittest.mock import patch, MagicMock
import struct
import socket
import builtins
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

import network_stress_tester as stress_tester

def test_checksum_computation():
    tester = stress_tester.NetworkStressTester("127.0.0.1", 80)
    data = b'\x00\x01\xF2\x03\x04\x05'  # Sample byte data
    assert isinstance(tester._checksum(data), int)
    assert 0 <= tester._checksum(data) <= 0xFFFF

def test_generate_syn_packet_structure():
    tester = stress_tester.NetworkStressTester("127.0.0.1", 80)
    packet = tester._generate_syn_packet()
    assert isinstance(packet, bytes)
    assert len(packet) >= 40  # IP header (20) + TCP header (20)

def test_resolve_target_ip():
    ip = stress_tester.resolve_target("127.0.0.1")
    assert ip == "127.0.0.1"

def test_resolve_target_domain(monkeypatch):
    monkeypatch.setattr(socket, "gethostbyname", lambda _: "192.0.2.1")
    ip = stress_tester.resolve_target("example.com")
    assert ip == "192.0.2.1"

def test_get_test_parameters_valid(monkeypatch):
    mock_inputs = iter(["127.0.0.1", "80", "10", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(mock_inputs))
    monkeypatch.setattr(stress_tester, "resolve_target", lambda x: x)
    params = stress_tester.get_test_parameters()
    assert params == ("127.0.0.1", 80, 10, 5)

def test_get_test_parameters_invalid(monkeypatch, capsys):
    mock_inputs = iter(["127.0.0.1", "70000", "10", "5"])  # Invalid port
    monkeypatch.setattr("builtins.input", lambda _: next(mock_inputs))
    with pytest.raises(SystemExit):
        stress_tester.get_test_parameters()
    out = capsys.readouterr().out
    assert "Invalid input" in out

def test_authorization_prompt_yes(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "yes")
    tester = stress_tester.NetworkStressTester("127.0.0.1", 80)
    assert tester._verify_authorization() is True

def test_authorization_prompt_no(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "no")
    tester = stress_tester.NetworkStressTester("127.0.0.1", 80)
    assert tester._verify_authorization() is False

def test_send_packets_mocked(monkeypatch):
    tester = stress_tester.NetworkStressTester("127.0.0.1", 80)
    tester.running = False  # Ensure the loop exits
    mock_socket = MagicMock()
    monkeypatch.setattr(socket, "socket", lambda *a, **k: mock_socket)
    tester._send_packets()
    mock_socket.close.assert_called()

def test_run_test_threads(monkeypatch):
    # Skip actual socket calls
    monkeypatch.setattr(stress_tester.NetworkStressTester, "_send_packets", lambda x: None)
    monkeypatch.setattr(stress_tester.NetworkStressTester, "_verify_authorization", lambda x: True)
    tester = stress_tester.NetworkStressTester("127.0.0.1", 80)
    tester.run_test(duration=1, thread_count=2)
    assert tester.packet_count >= 0  # Shouldn't crash or send real packets
