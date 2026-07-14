import requests
import sys

def get_url(request_url):
    return requests.get(request_url)

def get_content_type(request_url):
    return get_url(request_url).headers['content-type']


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(get_content_type(sys.argv[1]))
    else:
        print(get_content_type("https://automatetheboringstuff.com/files/rj.txt"))
