import requests

url = "http://127.0.0.1:8000/api/issues/"

# Note: In a real test, we would need to authenticate.
# Since we don't have a token here, let's see what response we get (401 vs 500)
data = {
    "title": "API Test Issue",
    "description": "Checking if endpoint works",
    "category": "ROADS",
    "priority": "MEDIUM",
    "ward": 1,
    "address": "123 Main St",
    "latitude": 19.1,
    "longitude": 72.8
}

print("Sending POST request to:", url)
try:
    response = requests.post(url, data=data)
    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())
except Exception as e:
    print("Error:", e)
