import httpx
import json

url = "http://127.0.0.1:8000/orders/"
data = {
    "customer_name": "Test Customer",
    "description": "Test Description"
}

try:
    response = httpx.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response Text: {response.text}")
except Exception as e:
    print(f"Error: {e}")
