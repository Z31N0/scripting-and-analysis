import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor

BASE_URL = "http://localhost:3000/searchPoint-"  # Replace with actual base URL
TOTAL_URLS = 5000
NUM_THREADS = 50  # Experiment with 5, 50, or 500 threads


def check_url(number):
    url = f"{BASE_URL}{number}"
    try:
        response = requests.get(url, timeout=3)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            if soup.find("img", id="cool"):
                print(f"Winner found at: {url}")
                return url
    except requests.RequestException:
        pass
    return None


def find_winner():
    with ThreadPoolExecutor(max_workers=NUM_THREADS) as executor:
        results = executor.map(check_url, range(TOTAL_URLS))

    winner_url = next((url for url in results if url), None)
    if winner_url:
        print(f"Winning URL: {winner_url}")
    else:
        print("Winner not found.")


if __name__ == "__main__":
    find_winner()
