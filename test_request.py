import requests

# Sending an HTTP GET request
url = "https://example.com"

try:
    response = requests.get(url, timeout=10)

    print("Website:", url)
    print("Status Code:", response.status_code)
    print("Response Headers:", response.headers)
    print("Content Type:", response.headers.get("Content-Type"))

    if response.status_code == 200:
        print("Website request successful!")
    else:
        print("Website returned a different status code.")

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
