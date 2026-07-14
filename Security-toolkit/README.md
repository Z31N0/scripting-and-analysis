# **SH9L7 Ethical Hacking Toolkit**  
*A comprehensive cybersecurity toolkit for the SACA project (CS@Howest, 2nd semester)*  

![GitHub](https://img.shields.io/badge/License-MIT-blue) ![Python](https://img.shields.io/badge/Python-3.8+-yellow)  



## **Modules Used**

| Tool Name                          | Imports                                                                                                                                                        |
|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mac Spoofer**                   | `subprocess`, `platform`, `re`, `winreg`, `time`, `random`, `itertools.islice`, `itertools.chain`, `typing.Optional`, `typing.List`, `typing.Dict`             |
| **Web Scraper**                   | `whois`, `socket`, `requests`, `ipwhois.IPWhois`, `re`, `bs4.BeautifulSoup`, `googlesearch.search`                                                             |
| **Fast Port Scanner**             | `scapy.all.sr1`, `scapy.all.IP`, `scapy.all.TCP`, `pathlib.Path`, `base64`, `datetime.datetime`, `datetime.timedelta`, `shutil`, `send2trash.send2trash`       |
| **File Transferer**               | `paramiko`, `getpass`, `logging`, `os`, `pathlib.Path`, `typing.Optional`                                                                                       |
| **Network Stress Tester**        | `socket`, `random`, `time`, `threading.Thread`, `sys`, `struct`                                                                                                 |
| **WiFi Deauther**                | `subprocess`, `re`, `csv`, `os`, `time`, `shutil`, `datetime.datetime`, `sys`                                                                                   |
| **Cookie Replayer**              | `selenium.webdriver`, `selenium.webdriver.chrome.options.Options`, `urllib.parse.urlparse`, `sys`                                                               |
| **File Encrypter & Steganography** | `os`, `sys`, `time`, `threading`, `getpass.getpass`, `hashlib`, `cryptography.fernet.Fernet`, `cryptography.hazmat.*`, `base64`, `mimetypes`                  |
| **File Finder & Email Extractor** | `fnmatch`, `glob`, `http.client`, `json`, `re`, `sys`, `email.message_from_file`, `urllib.parse.urlparse`, `pathlib.Path`                                     |

---
## **🚀 Features**  

| Tool                             | Description                                                  | Supported Platforms                 |
|----------------------------------|--------------------------------------------------------------|-------------------------------------|
| **MAC Spoofer**                  | Change or randomize MAC addresses                            | Linux, macOS, Windows               |
| **Web Scraper**                  | Domain lookup, subdomain enumeration, email and social media extraction | Cross-platform                     |
| **Port Scanner**                 | Fast SYN-based port scanning with logging                    | Cross-platform                      |
| **SSH/SFTP Transfer**            | Secure file transfers using password, key, or MFA authentication | Cross-platform                  |
| **Network Stress Tester**        | Perform SYN flood DoS tests (for research/education only)     | Cross-platform                      |
| **WiFi Deauther**                | Deauthenticate devices from WiFi networks                    | Linux (requires monitor-mode NIC)   |
| **Cookie Replayer**              | Simulate session hijacking using captured cookies            | Cross-platform                      |
| **Steganography & Encryption**   | Hide and extract encrypted files within images               | Cross-platform                      |
| **File/Email/Web Tool**          | Search for emails in files, validate addresses, and check HTTP responses | Cross-platform              |


---

## **⚡ Quick Start**  

### **Installation**  
  ```bash
  $ pip install -r requirements.txt
  ```

### Usage
#### Interactive Mode (Menu-driven)
  ```bash
  $ python ./src/main.py
  ```
#### CLI Mode (Direct tool execution)
  ```bash
  $ python ./src/main.py --tool <tool_name>
  ```
- Available Tools:
  - mac_spoofing 
  - web_scraping 
  - port_scanner 
  - file_transfer 
  - stress_tester 
  - wifi_deauther 
  - cookie_replay 
  - stego_crypt
  - file_email

- For help:

  ```bash
  $ python main.py -h
  ```
---
## 🔍 Detailed Feature Breakdown
### 1. MAC Spoofer
   - Cross-platform: supports Linux, macOS, and Windows (requires wmic on Windows). 
   - Choose a network interface from the menu. 
   - Set a random or custom MAC address. 
   - Option to restore original MAC address later.

### 2. Web Scraping Toolkit
  - IP/Domain Lookup: retrieves registrar, contact email, creation & expiration dates, and name servers. 
  - Subdomain Enumeration:
    - Uses a default wordlist (or specify your own). 
  - Email & Social Media Scraper:
    - Extracts email addresses and social links from a web page. 
  - Google Dork CLI Tool:
    - Run custom dorks like site:howest filetype:pdf and retrieve up to 10 results (editable for more).

### 3. Port Scanner
  - Input target IP and comma-separated ports. 
  - Performs SYN-based scans. 
  - Logs results in:
    - Plaintext 
    - Base64-encoded format 
  - Log Manager:
    - List logs 
    - Delete specific log 
    - Delete logs older than X days 
    - Archive old logs
    - **Note:** Base64 logs must be deleted manually
    
### 4. SSH/SFTP File Transfer
  - Transfer files securely over SSH. 
  - Prompts for:
    - Remote host and port 
    - Username 
    - Authentication method (Password, SSH key, or MFA)
    - Local and remote file paths

### 5. Network Stress Tester
   - SYN flood-based DoS attack. 
   - Requires user authorization (with multiple warnings). 
   - Includes:
     - Domain resolution 
     - Target port selection 
     - Custom duration 
     - Multithreading

### 6. WiFi Deauther
   - Requires NIC with monitor mode capability. 
   - Scan and list nearby networks. 
   - Select and deauthenticate users from target network.
   - Note: doesn't work on every network

### 7. Cookie Replay
   - Simulates session hijacking by injecting cookies. 
   - Prompts:
     - Cookie name 
     - Cookie value 
     - Target URL 
   - Launches a browser with the spoofed session.

### 8. Steganography
   - Encrypt or decrypt files using a password (PBKDF2 key derivation). 
   - Hide or extract files in/from images. 
   - Optional encryption of hidden files for added security.

### 9. files, emails and web recon tool
   - Scan directory for emails in files
   - Check http response of a url
   - Parse .eml file
   - List files using wildcard pattern (fnmatch)
   - List files using recursive glob pattern

---
⚠️ Legal Disclaimer
This toolkit is only for educational and authorized security testing. Unauthorized use is illegal. By using SH9L7, you agree to comply with all applicable laws.

📝 Credits
Author: Zeiniddin
License: MIT

