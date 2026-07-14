import pytest
from unittest.mock import MagicMock
import subprocess
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import wifi_deauther


def test_check_requirements_all_tools_present(monkeypatch):
    """Test when all required tools are present"""
    monkeypatch.setattr(subprocess, "run", lambda *args, **kwargs: MagicMock())

    try:
        wifi_deauther.check_requirements()
    except SystemExit:
        pytest.fail("check_requirements() exited unexpectedly when tools are present")


def test_check_requirements_missing_tools(monkeypatch, capsys):
    """Test when tools are missing and SystemExit is expected"""
    call_count = 0

    def fake_run(*args, **kwargs):
        nonlocal call_count
        if call_count == 0:
            call_count += 1
            raise FileNotFoundError
        return MagicMock()

    monkeypatch.setattr(subprocess, "run", fake_run)

    with pytest.raises(SystemExit):
        wifi_deauther.check_requirements()

    captured = capsys.readouterr()
    assert "Missing required tools" in captured.out
