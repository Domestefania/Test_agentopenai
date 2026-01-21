
import requests
import json

url = "http://127.0.0.1:50505/chat"
headers = {"Content-Type": "application/json"}
payload = {
    "messages": [{"role": "user", "content": "hello"}],
    "session_state": None
}

try:
    response = requests.post(url, json=payload)
    print(f"Status: {response.status_code}")
    print(response.text)
except Exception as e:
    print(f"Error: {e}")
