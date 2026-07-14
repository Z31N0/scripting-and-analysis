import pytest
from unittest.mock import patch, MagicMock
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from file_transfer import SFTPManager

def test_validate_key_returns_key():
    manager = SFTPManager("localhost")
    with patch("os.path.exists", return_value=True), \
         patch("paramiko.RSAKey.from_private_key_file", return_value="dummy_key"):
        key = manager._validate_key("~/.ssh/id_rsa")
        assert key == "dummy_key"

def test_connect_with_password():
    manager = SFTPManager("localhost")
    with patch.object(manager.ssh, "connect") as mock_connect:
        result = manager.connect("user", password="1234")
        assert result is True
        mock_connect.assert_called_once()

def test_transfer_file_success():
    manager = SFTPManager("localhost")
    with patch("os.path.exists", return_value=True), \
         patch.object(manager.ssh, "open_sftp") as mock_sftp:
        sftp = MagicMock()
        mock_sftp.return_value.__enter__.return_value = sftp
        result = manager.transfer_file("local.txt", "/remote/path.txt")
        assert result is True
        assert sftp.put.call_count == 2

def test_close_connection():
    manager = SFTPManager("localhost")
    with patch.object(manager.ssh, "get_transport", return_value=MagicMock(is_active=lambda: True)), \
         patch.object(manager.ssh, "close") as mock_close:
        manager.close()
        mock_close.assert_called_once()
