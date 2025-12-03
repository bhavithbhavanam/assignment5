import httpx
import sys

try:
    response = httpx.get("http://127.0.0.1:8000/orders/")
    print(f"Status Code: {response.status_code}")
    print(f"Response Text: {response.text}")
except Exception as e:
    print(f"Error: {e}")
