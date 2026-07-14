import requests
from http import HTTPStatus

def example_request(request_url = 'https://automatetheboringstuff.com/files/rj.txt'):
    res = requests.get(request_url)

    assert(res.status_code == requests.codes.ok)
    assert(res.status_code == HTTPStatus.OK) #compatible with http module from standard lib

    print("The size of the HTTP response is:\n>", len(res.text))
    print("*"*50)
    print("This is the first chunk of response:\n>", res.text[:250])

def failed_request(request_url="https://www.howest.be/saca"):
    res = requests.get(request_url)
    try:
        res.raise_for_status()
    except Exception as exc:
        print('There was a problem: %s' % (exc))


def download_content(request_url = 'https://automatetheboringstuff.com/files/rj.txt'):
    res = requests.get(request_url)
    res.raise_for_status()
    with open("dnl_romeo_juliet.txt", 'wb') as fp:
        for chunk in res.iter_content(chunk_size=128):
            fp.write(chunk)

example_request()
# failed_request()
# download_content()

"""
This is an example provided by Al Sweigart:
https://automatetheboringstuff.com/2e/chapter12/
"""