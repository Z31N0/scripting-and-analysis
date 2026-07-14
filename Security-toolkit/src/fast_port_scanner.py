#!/usr/bin/env python3
from scapy.all import sr1, IP, TCP
from pathlib import Path
import base64
from datetime import datetime, timedelta
import shutil
from send2trash import send2trash


def scan_host(host, ports_to_check):
    """Scan a single host for open ports"""
    open_ports = []
    for port in ports_to_check:
        # Send SYN packet
        pkt = IP(dst=host) / TCP(dport=port, flags="S")
        resp = sr1(pkt, timeout=1, verbose=0)

        # Check for SYN-ACK response
        if resp and resp.haslayer(TCP) and resp[TCP].flags == 0x12:
            open_ports.append(port)
            # Send RST to close the connection
            sr1(IP(dst=host) / TCP(dport=port, flags="R"), timeout=1, verbose=0)
    return open_ports


def save_results(host, ports, log_dir):
    """Save scan results with base64 encoded backup"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = log_dir / f"scan_{host}_{timestamp}.log"

    results = f"Scan of {host} at {timestamp}\nOpen ports: {ports}"

    # Save plain text
    with open(log_file, "w") as f:
        f.write(results)

    # Save base64 encoded version
    with open(log_file.with_suffix(".b64"), "w") as f:
        f.write(base64.b64encode(results.encode()).decode())

    print(f"Results saved to {log_file}")


def manage_logs(log_dir):
    """Handle log management with user options"""
    logs = sorted(log_dir.glob("*.log"))

    if not logs:
        print("No log files found to manage.")
        return

    print("\nLog Management Options:")
    print("1. List all log files")
    print("2. Delete specific log file")
    print("3. Delete logs older than X days")
    print("4. Archive old logs")
    print("5. Exit log management")

    try:
        choice = int(input("Enter your choice (1-5): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if choice == 1:
        print("\nAvailable log files:")
        for i, log in enumerate(logs, 1):
            print(f"{i}. {log.name} - {datetime.fromtimestamp(log.stat().st_mtime)}")

    elif choice == 2:
        print("\nSelect a log file to delete:")
        for i, log in enumerate(logs, 1):
            print(f"{i}. {log.name}")
        try:
            file_num = int(input("Enter file number to delete: ")) - 1
            if 0 <= file_num < len(logs):
                send2trash(str(logs[file_num]))
                print(f"Moved {logs[file_num].name} to trash")
            else:
                print("Invalid file number")
        except ValueError:
            print("Invalid input")

    elif choice == 3:
        try:
            days = int(input("Delete logs older than how many days? "))
            cutoff = datetime.now() - timedelta(days=days)
            deleted = 0
            for log in logs:
                if datetime.fromtimestamp(log.stat().st_mtime) < cutoff:
                    send2trash(str(log))
                    deleted += 1
            print(f"Moved {deleted} log files to trash")
        except ValueError:
            print("Invalid number of days")

    elif choice == 4:
        archive_dir = log_dir / "archive"
        archive_dir.mkdir(exist_ok=True)
        try:
            keep = int(input("How many recent logs to keep? "))
            if keep < 0:
                raise ValueError
            moved = 0
            for log in logs[:-keep]:
                shutil.move(str(log), archive_dir / log.name)
                moved += 1
            print(f"Archived {moved} log files")
        except ValueError:
            print("Invalid number")

    elif choice == 5:
        return

    else:
        print("Invalid choice")


def main():
    """Main execution function"""
    try:
        # Get user input
        ports_input = input('Enter ports to scan (comma-separated, e.g. 22,80,443): ')
        ports = [int(p.strip()) for p in ports_input.split(',')]
        target = input('Enter target IP: ').strip()

        # Setup logging
        log_dir = Path("scan_logs")
        log_dir.mkdir(exist_ok=True)

        # Scan host
        print(f"\nScanning {target}...")
        open_ports = scan_host(target, ports)
        print(f"Open ports on {target}: {open_ports}")

        # Save results
        save_results(target, open_ports, log_dir)

        # Offer log management
        while True:
            manage = input("\nManage log files? (y/n): ").lower()
            if manage == 'y':
                manage_logs(log_dir)
            elif manage == 'n':
                break
            else:
                print("Please enter 'y' or 'n'")

    except ValueError:
        print("Invalid input! Please enter ports as numbers separated by commas.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()