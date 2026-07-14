#!/usr/bin/env python3
import fnmatch
import glob
import http.client
import json
import re
import sys
from email import message_from_file
from urllib.parse import urlparse
from pathlib import Path

def find_emails_in_file(file_path):
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    try:
        with open(file_path, 'r', errors='ignore') as f:
            return re.findall(pattern, f.read())
    except Exception as e:
        print(f"[!] Error reading {file_path}: {e}")
        return []

def scan_directory_for_emails(directory, pattern="*.txt"):
    found = {}
    try:
        for path in Path(directory).rglob(pattern):
            emails = find_emails_in_file(path)
            if emails:
                found[str(path)] = emails
        return found
    except Exception as e:
        print(f"[!] Scan failed: {e}")
        return {}

def check_http_response(url):
    try:
        if not urlparse(url).scheme:
            url = 'http://' + url
        parsed = urlparse(url)
        conn = http.client.HTTPConnection(parsed.netloc, timeout=10)
        conn.request("HEAD", parsed.path or "/")
        res = conn.getresponse()
        headers = dict(res.getheaders())
        return {"url": url, "status": res.status, "headers": headers}
    except Exception as e:
        return {"url": url, "error": str(e)}
    finally:
        try:
            conn.close()
        except:
            pass

def parse_eml_file(file_path):
    try:
        with open(file_path, 'r', errors='ignore') as f:
            msg = message_from_file(f)
        return {
            "from": msg.get("From"),
            "subject": msg.get("Subject")
        }
    except Exception as e:
        print(f"[!] Failed to parse .eml file {file_path}: {e}")
        return {}

def list_matching_files(directory, pattern):
    return [str(p) for p in Path(directory).iterdir() if fnmatch.fnmatch(p.name, pattern)]

def glob_files_recursive(pattern):
    return glob.glob(pattern, recursive=True)

def save_report(report):
    try:
        with open("report.json", "w") as f:
            json.dump(report, f, indent=4)
        print("[+] Report saved to report.json")
    except Exception as e:
        print(f"[!] Could not save report: {e}")

def main():
    report = {}
    while True:
        print("\nMenu:")
        print("1. Scan directory for emails")
        print("2. Check HTTP response of a URL")
        print("3. Parse .eml file")
        print("4. List files using wildcard pattern (fnmatch)")
        print("5. List files using recursive glob pattern")
        print("0. Exit")

        choice = input("Select an option (0-5): ").strip()
        match choice:
            case "1":
                directory = input("Enter directory to scan: ").strip()
                pattern = input("Enter file pattern (default: *.txt): ").strip() or "*.txt"
                emails = scan_directory_for_emails(directory, pattern)
                if emails:
                    report["emails_found"] = emails
                    print(f"[+] Found emails in {len(emails)} files.")
                else:
                    print("[-] No emails found.")
                save_report(report)

            case "2":
                url = input("Enter URL: ").strip()
                result = check_http_response(url)
                if "error" in result:
                    print(f"[-] Error: {result['error']}")
                else:
                    print(f"[+] Status: {result['status']}")
                    print(f"[+] Headers:\n{json.dumps(result['headers'], indent=2)}")
                report["http_check"] = result
                save_report(report)

            case "3":
                eml_path = input("Enter path to .eml file: ").strip()
                info = parse_eml_file(eml_path)
                if info:
                    print(f"[+] From: {info['from']}")
                    print(f"[+] Subject: {info['subject']}")
                    report["eml_info"] = info
                else:
                    print("[-] Failed to extract info from .eml file.")
                save_report(report)

            case "4":
                directory = input("Enter directory: ").strip()
                pattern = input("Enter pattern (e.g., *.log): ").strip()
                matches = list_matching_files(directory, pattern)
                if matches:
                    print("[+] Matching files:")
                    for m in matches:
                        print(f" - {m}")
                    report["fnmatch_matches"] = matches
                else:
                    print("[-] No matches found.")
                save_report(report)

            case "5":
                pattern = input("Enter glob pattern (e.g., **/*.log): ").strip()
                matches = glob_files_recursive(pattern)
                if matches:
                    print("[+] Glob matches:")
                    for m in matches:
                        print(f" - {m}")
                    report["glob_matches"] = matches
                else:
                    print("[-] No matches found.")
                save_report(report)

            case "0":
                print("[+] Exiting.")
                break

            case _:
                print("[-] Invalid choice.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Interrupted by user.")
        sys.exit(1)
