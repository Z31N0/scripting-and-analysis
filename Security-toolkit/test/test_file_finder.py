import pytest
import tempfile
from pathlib import Path
from unittest.mock import patch, mock_open, MagicMock
import builtins
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import file_finder

def test_find_emails_in_file(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Contact: test@example.com or admin@site.org")
    emails = file_finder.find_emails_in_file(file)
    assert "test@example.com" in emails
    assert "admin@site.org" in emails

def test_find_emails_in_file_handles_errors(monkeypatch):
    monkeypatch.setattr("builtins.open", lambda *a, **k: (_ for _ in ()).throw(Exception("fail")))
    assert file_finder.find_emails_in_file("fake.txt") == []

def test_scan_directory_for_emails(tmp_path):
    file1 = tmp_path / "a.txt"
    file2 = tmp_path / "b.txt"
    file1.write_text("hello@test.com")
    file2.write_text("no emails here")

    result = file_finder.scan_directory_for_emails(tmp_path)
    assert str(file1) in result
    assert "hello@test.com" in result[str(file1)]
    assert str(file2) not in result

def test_check_http_response_success(monkeypatch):
    mock_conn = MagicMock()
    mock_conn.getresponse.return_value.status = 200
    mock_conn.getresponse.return_value.getheaders.return_value = [("Content-Type", "text/html")]
    monkeypatch.setattr(file_finder.http.client, "HTTPConnection", lambda *a, **k: mock_conn)
    result = file_finder.check_http_response("http://example.com")
    assert result["status"] == 200
    assert "Content-Type" in result["headers"]

def test_check_http_response_failure(monkeypatch):
    monkeypatch.setattr(file_finder.http.client, "HTTPConnection", lambda *a, **k: (_ for _ in ()).throw(Exception("boom")))
    result = file_finder.check_http_response("http://fail.test")
    assert "error" in result

def test_parse_eml_file(tmp_path):
    content = "From: test@example.com\nSubject: Hello World\n\nThis is the body."
    eml_file = tmp_path / "email.eml"
    eml_file.write_text(content)
    result = file_finder.parse_eml_file(eml_file)
    assert result["from"] == "test@example.com"
    assert result["subject"] == "Hello World"

def test_parse_eml_file_error(monkeypatch):
    monkeypatch.setattr("builtins.open", lambda *a, **k: (_ for _ in ()).throw(Exception("boom")))
    result = file_finder.parse_eml_file("bad.eml")
    assert result == {}

def test_list_matching_files(tmp_path):
    (tmp_path / "a.log").write_text("x")
    (tmp_path / "b.txt").write_text("x")
    matches = file_finder.list_matching_files(tmp_path, "*.log")
    assert any("a.log" in m for m in matches)
    assert all(".txt" not in m for m in matches)

def test_glob_files_recursive(tmp_path):
    nested = tmp_path / "sub"
    nested.mkdir()
    (nested / "x.log").write_text("data")
    pattern = str(tmp_path / "**" / "*.log")
    matches = file_finder.glob_files_recursive(pattern)
    assert any("x.log" in m for m in matches)

