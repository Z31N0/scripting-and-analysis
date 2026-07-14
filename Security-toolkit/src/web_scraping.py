#!/usr/bin/env python3
import whois
import socket
import requests
from ipwhois import IPWhois
import re
from bs4 import BeautifulSoup
from googlesearch import search


def main():
    while True:
        print(
            "----------\n1. IP / Domain whois lookup\n2. Subdomain Enumeration\n3. Email & Social Media Scraper\n4. Google Dorking Automation\n0. Exit")

        try:
            choice = int(input("Enter your choice(0-4): "))
        except ValueError:
            print("Invalid input. Please try again.")
            continue

        match choice:
            case 1:
                ip_domain = input("----------\nEnter IP/Domain: ")
                if is_ip_address(ip_domain):
                    whois_ip_lookup(ip_domain)
                else:
                    whois_lookup(ip_domain)
            case 2:
                url = input("----------\nEnter URL: ")
                wordlist = input("----------\nEnter Wordlist(full path) OR press Enter to use default: ")
                if wordlist == '':
                    wordlist = './wordlists/subdomain.txt'
                subdomain_scan(url, wordlist)
            case 3:
                url = input("----------\nEnter URL: ")
                scrape_emails_and_social_links(url)
            case 4:
                query = input("----------\nEnter a query (e.g. site:example.com filetype:pdf): ")
                google_dorking(query)
            case 0:
                break
            case _:
                print("Invalid choice. Please try again.")
                continue

        break


# IP/Domain whois lookup functions
def is_ip_address(domain):
    try:
        socket.inet_aton(domain)
        return True
    except socket.error:
        return False

def whois_lookup(domain):
    try:
        domain_info = whois.whois(domain)
        print(f"Domain: {domain_info.domain_name}")
        print(f"Registrar: {domain_info.registrar}")
        print(f"Email: {domain_info.email}")
        print(f"Creation Date: {domain_info.creation_date}")
        print(f"Expiration Date: {domain_info.expiration_date}")
        print(f"Name Servers: {domain_info.name_servers}")
    except Exception as e:
        print(f"WHOIS lookup failed: {str(e)}")

def whois_ip_lookup(ip):
    try:
        res = IPWhois(ip).lookup_rdap(depth=1)
        net = res.get("network", {})
        print(f"IP Address: {ip}")
        print(f"IP Range: {net.get('start_address')} - {net.get('end_address')}")
        print(f"ASN: {res.get('asn')}")
        print(f"ASN Description: {res.get('asn_description')}")
        print(f"Country: {net.get('country')}")
        print(f"Network Name: {net.get('name')}")
    except Exception as e:
        print(f"WHOIS lookup failed: {str(e)}")

# Subdomain Enumeration
def subdomain_scan(domain, wordlist):
    try:
        with open(wordlist, "r") as f:
            subdomains = f.read().splitlines()

        print("Scanning... Press Ctrl+C to stop.\n")

        for sub in subdomains:
            url = f"http://{sub}.{domain}"
            try:
                response = requests.get(url, timeout=3)
                if response.status_code == 200:
                    print(f"[+] Found: {url}")
            except requests.RequestException:
                continue

    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
    except Exception as e:
        print(f"Subdomain scan failed: {str(e)}")

# Email & Social Media Scraper
def scrape_emails_and_social_links(url):
    try:
        # Add https:// if not present
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url

        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract emails
        emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", response.text)
        print(f"Emails found: {set(emails)}")

        # Extract social links
        social_links = []
        for link in soup.find_all('a', href=True):
            href = link['href']
            if any(social in href for social in ["facebook.com", "twitter.com", "linkedin.com"]):
                social_links.append(href)

        print(f"Social links: {social_links}")

    except Exception as e:
        print(f"Scraping failed: {str(e)}")

# Google Dorking Automation
def google_dorking(query, num_results=10, delay=2):
    try:
        print(f"[*] Searching for: {query}")
        # Corrected search parameters
        for result in search(
            query,
            num=num_results,  # Changed from num_results to num
            stop=num_results,
            pause=delay
        ):
            print(f"[+] Found: {result}")
    except Exception as e:
        print(f"[!] Error: {e}")


if __name__ == "__main__":
    main()