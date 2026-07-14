from bs4 import BeautifulSoup
import requests
import os
import parse_emails
from parse_emails import EmailHTMLExtractionException

with open("emails.txt", 'r') as fp:
    for email in fp.readlines():
        email_path = email.strip()  # Remove newline/spaces

        # Skip hidden/system files (like "._filename.eml")
        if os.path.basename(email_path).startswith("._") or not email_path.endswith(".eml"):
            print(f"Skipping invalid file: {email_path}")
            continue

        try:
            email_content = parse_emails.read_email_file(email_path)  # Read email
            html_content = parse_emails.get_html(email_content)  # Extract HTML part
        except EmailHTMLExtractionException:
            print(f"Removing {email_path}: No HTML content found.")
            os.remove(email_path)  # Remove emails without HTML
            continue  # Skip to the next email
        except FileNotFoundError:
            print(f"File not found, skipping: {email_path}")
            continue  # Skip missing files

        # If we reach here, the email has HTML content
        print(f"Processing {email_path}...")  # Debugging output

        # Save the HTML to a separate file for reference
        html_filename = email_path + "_content.html"
        with open(html_filename, 'w', encoding="utf-8") as html_file:
            html_file.write(html_content)

        # Parse the HTML content with BeautifulSoup
        soup = BeautifulSoup(html_content, 'html.parser')

        # Extract all links
        links = [a['href'] for a in soup.find_all('a', href=True)]
        # Check if the links are still active
        for link in links:
            try:
                response = requests.get(link, timeout=5)
                print(f"URL: {link} | Status: {response.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"URL: {link} | Error: {e}")