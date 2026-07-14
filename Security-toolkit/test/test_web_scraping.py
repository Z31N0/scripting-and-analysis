import pytest
from unittest.mock import patch, MagicMock, mock_open
import sys
import os
import web_scraping

def test_is_ip_address():
    assert web_scraping.is_ip_address("8.8.8.8") is True
    assert web_scraping.is_ip_address("example.com") is False

def test_whois_lookup_success():
    mock_data = MagicMock()
    mock_data.domain_name = "example.com"
    mock_data.registrar = "Test Registrar"
    mock_data.email = "admin@example.com"
    mock_data.creation_date = "2020-01-01"
    mock_data.expiration_date = "2025-01-01"
    mock_data.name_servers = ["ns1.example.com"]

    with patch("whois.whois", return_value=mock_data):
        web_scraping.whois_lookup("example.com")

def test_whois_ip_lookup_success():
    mock_result = {
        "asn": "AS12345",
        "asn_description": "Example ASN",
        "network": {
            "start_address": "8.8.8.0",
            "end_address": "8.8.8.255",
            "country": "US",
            "name": "GOOGLE"
        }
    }
    with patch("ipwhois.IPWhois.lookup_rdap", return_value=mock_result):
        web_scraping.whois_ip_lookup("8.8.8.8")

def test_subdomain_scan_finds_one():
    mock_response = MagicMock()
    mock_response.status_code = 200
    with patch("builtins.open", mock_open(read_data="www\nblog")), \
         patch("requests.get", return_value=mock_response):
        web_scraping.subdomain_scan("example.com", "dummy_wordlist.txt")

def test_scrape_emails_and_social_links():
    html = '''
        <html>
            <body>
                <a href="https://facebook.com/test">FB</a>
                <a href="mailto:test@example.com">Email</a>
            </body>
        </html>
    '''
    mock_response = MagicMock()
    mock_response.text = html

    with patch("requests.get", return_value=mock_response):
        web_scraping.scrape_emails_and_social_links("example.com")

def test_google_dorking_runs():
    with patch("web_scraping.search", return_value=["http://result1.com", "http://result2.com"]):
        web_scraping.google_dorking("site:example.com")
