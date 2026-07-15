# scripting-and-analysis

Python scripting practice, plus a fully-built ethical hacking toolkit.

## What's inside

### `Exercises/`
A set of numbered Python scripting exercises (1–16), regex practice, and mock exam material — general scripting and problem-solving reps.

### `Security-toolkit/`
A menu-driven, modular CLI toolkit built for a cybersecurity course project (SACA, CS@Howest). Runs interactively (`python ./src/main.py`) or via direct CLI flags (`python ./src/main.py --tool <tool_name>`).

**Included tools:**

| Tool | What it does |
|---|---|
| MAC Spoofer | Change or randomize a device's MAC address |
| Web Scraper | Domain lookup, subdomain enumeration, email/social extraction |
| Port Scanner | Fast SYN-based port scanning with logging |
| SSH/SFTP File Transfer | Secure transfers via password, key, or MFA |
| Network Stress Tester | SYN flood testing (research/education use) |
| WiFi Deauther | Deauthenticate devices from a WiFi network (Linux, monitor-mode NIC) |
| Cookie Replayer | Simulate session hijacking via captured cookies |
| Steganography & Encryption | Hide and encrypt files inside images |
| File/Email Finder | Search files for emails, validate addresses, check HTTP responses |

## Tech stack

Python 3.8+, with `scapy`, `paramiko`, `selenium`, `cryptography`, `BeautifulSoup`, `ipwhois`, and others depending on the module — see `Security-toolkit/used_modules.md` for the full breakdown.

## Structure

```
Exercises/
  exercise-1 ... exercise-16, regex-1, regex-2, mock-exam/
Security-toolkit/
  src/
  wordlists/
  scan_logs/
  requirements.txt
```

## ⚠️ Disclaimer

The Security-toolkit contains offensive security tools (deauth, stress testing, spoofing, etc.) built strictly for educational use in a controlled coursework environment. Use only on networks and systems you own or have explicit permission to test.
