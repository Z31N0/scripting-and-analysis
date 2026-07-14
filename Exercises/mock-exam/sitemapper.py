'''
Create a Python program that takes a random website as input and maps out all the internal and external hyperlinks. The program should categorize these hyperlinks into two collections: internal and external. Additionally, ensure that each hyperlink is visited only once, even if it has multiple parent and child hyperlinks.
Instructions:
Input: The program should accept a random website URL as input.
Hyperlink Extraction: Loop through the website and extract all hyperlinks.
Categorization:
If a hyperlink is an internal referral, follow the hyperlink and continue the process.
If a hyperlink is an external referral, save it in a separate collection.
Collections:
Maintain two collections: one for internal hyperlinks and one for external hyperlinks.
Ensure that each hyperlink is visited only once.
Hierarchy:
Each hyperlink can have multiple parent and child hyperlinks.
Represent the hierarchy as follows:
Internal:
Home - Children: contact, team, history
Contact - Children: external google maps, mail:info@test.com
Parent: Home, Team, History
History - Children: none
Parents: Home
External: Google.com, Instagram.com, Facebook.com
Example Output:
Internal:
1. Home - Children: contact, team, history
2. Contact - Children: external: maps.google.com, mail:info@test.com
   - Parent: Home, Team, History
3. History - Children: none
   - Parents: Home
External:
- maps.google.com
- instagram.com/test
- facebook.com/test
'''
import requests
from bs4 import BeautifulSoup
import re

def main():
    url = input("Enter a random website URL: ")
    if valid_url(url):
        print(get_all_hrefs(url))
    else:
        url = input("Enter a VALID website URL: ")

def valid_url(url):
    if url.startswith("https://") or url.startswith("http://"):
        return True
    return False

def get_all_hrefs(url):
    try:
        # Send a GET request to the URL
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors

        # Parse the HTML content of the page using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all <a> tags and extract their href attributes
        hrefs = [a['href'] for a in soup.find_all('a', href=True)]

        return sort_hrefs(hrefs,url)

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return None

    except KeyError:
        print("No 'href' attributes found.")
        return None

def sort_hrefs(hrefs,url):
    internal_hrefs = []
    external_hrefs = []
    for href in hrefs:
        stripped_href = strip_url(href)
        stripped_url = strip_url(url)
        if stripped_href.startswith(stripped_url) or stripped_href.startswith('/'):
            internal_hrefs.append(href)
        else :
            external_hrefs.append(href)
    return f'internal urls:{internal_hrefs}\n external urls:{external_hrefs}'


def strip_url(url):
    return re.sub(r"https?://(www\.)?", "", url)

if __name__ == '__main__':
    main()








