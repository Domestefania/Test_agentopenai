import json
import urllib.request
import urllib.error

url = "http://127.0.0.1:50505/chat"
headers = {"Content-Type": "application/json"}
data = {
    "messages": [
        {"role": "user", "content": "cuales son los clientes que mas compran?"}
    ]
}

req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers)

try:
    print(f"📡 Enviando petición a {url}...")
    with urllib.request.urlopen(req) as response:
        print(f"✅ Status Code: {response.getcode()}")
        result = json.loads(response.read().decode('utf-8'))
        print("📄 Respuesta JSON:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
except urllib.error.HTTPError as e:
    print(f"❌ HTTP Error: {e.code}")
    print(e.read().decode('utf-8'))
except Exception as e:
    print(f"❌ Error: {e}")
