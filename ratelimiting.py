import requests
import concurrent.futures
import time

URL = "http://localhost:8000/signup"  # Change to your actual endpoint
DATA = {
    "email": "test@example.com",
    "password": "test123"
}

def send_request(i):
    response = requests.post(URL, json=DATA)
    print(f"Request {i}: Status {response.status_code}")
    return response.status_code

# Send 100 requests quickly
start = time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
    results = list(executor.map(send_request, range(100)))
end = time.time()

print(f"Finished in {end - start:.2f} seconds")
