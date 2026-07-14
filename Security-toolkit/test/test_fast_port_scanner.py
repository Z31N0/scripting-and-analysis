import pytest
from unittest.mock import patch, mock_open, MagicMock
from pathlib import Path
from datetime import datetime, timedelta
import tempfile
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import fast_port_scanner


def test_scan_host_opens_ports(monkeypatch):
    mock_response = MagicMock()
    mock_response.haslayer.return_value = True
    mock_response.__getitem__.return_value.flags = 0x12

    monkeypatch.setattr(fast_port_scanner, "sr1", lambda *args, **kwargs: mock_response)

    result = fast_port_scanner.scan_host("127.0.0.1", [22, 80])
    assert result == [22, 80]

def test_scan_host_no_response(monkeypatch):
    monkeypatch.setattr(fast_port_scanner, "sr1", lambda *args, **kwargs: None)
    result = fast_port_scanner.scan_host("127.0.0.1", [22])
    assert result == []

def test_save_results_creates_files(tmp_path):
    host = "localhost"
    ports = [22, 80]
    log_dir = tmp_path
    fast_port_scanner.save_results(host, ports, log_dir)

    files = list(log_dir.glob("*.log"))
    b64_files = list(log_dir.glob("*.b64"))

    assert len(files) == 1
    assert len(b64_files) == 1

    with open(files[0]) as f:
        content = f.read()
        assert "localhost" in content
        assert "22" in content

def test_manage_logs_list(monkeypatch, tmp_path):
    # Create fake logs
    log_file = tmp_path / "test.log"
    log_file.write_text("dummy log")

    monkeypatch.setattr("builtins.input", lambda _: "1")
    monkeypatch.setattr(fast_port_scanner, "send2trash", lambda path: None)

    with patch("builtins.print") as mock_print:
        fast_port_scanner.manage_logs(tmp_path)
        mock_print.assert_any_call("\nAvailable log files:")

def test_manage_logs_delete_specific(monkeypatch, tmp_path):
    log_file = tmp_path / "delme.log"
    log_file.write_text("delete this")
    monkeypatch.setattr("builtins.input", lambda prompt: "2" if "choice" in prompt else "1")
    deleted = []

    def fake_send2trash(path):
        deleted.append(path)

    monkeypatch.setattr(fast_port_scanner, "send2trash", fake_send2trash)

    with patch("builtins.print"):
        fast_port_scanner.manage_logs(tmp_path)

    assert len(deleted) == 1
    assert "delme.log" in deleted[0]

def test_manage_logs_archive(monkeypatch, tmp_path):
    # Create 3 logs
    for i in range(3):
        (tmp_path / f"log_{i}.log").write_text("test")

    monkeypatch.setattr("builtins.input", lambda prompt: "4" if "choice" in prompt else "1")
    with patch("builtins.input", side_effect=["4", "1"]), patch("builtins.print"):
        fast_port_scanner.manage_logs(tmp_path)

    archive_dir = tmp_path / "archive"
    assert archive_dir.exists()
    assert len(list(archive_dir.glob("*.log"))) >= 2
