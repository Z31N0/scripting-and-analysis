import requests

def print_response_type(request_url):
    res = requests.get(request_url)
    print(res.headers['content-type'])

# Compare the HTTP response type, an API call is simply an HTTP request, with a JSON response
print_response_type("https://howest.be")
print_response_type("https://automatetheboringstuff.com/files/rj.txt")
print_response_type("https://api.github.com/repos/psf/requests")

res = requests.get("https://api.github.com/repos/psf/requests")

print(type(res.json()))


