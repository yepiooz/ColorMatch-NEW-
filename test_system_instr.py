import json
import urllib.request
import urllib.error

API_KEY = "AIzaSyBE8wcYBuFLSfbMH5TxpKqA41SIxaavWyY"
# Test v1
URL = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"

payload = {
    "system_instruction": {
        "parts": [
            {"text": "You are a helpful assistant."}
        ]
    },
    "contents": [
        {
            "parts": [
                {"text": "Hello"}
            ],
            "role": "user"
        }
    ]
}

print("Testing v1 with system_instruction...")
try:
    req = urllib.request.Request(
        URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as response:
        print(f"Status: {response.status}")
        # print(response.read().decode("utf-8"))
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code}")
    print(e.read().decode("utf-8"))

# Test v1beta
URL_BETA = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"
print("\nTesting v1beta with system_instruction...")
try:
    req = urllib.request.Request(
        URL_BETA,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as response:
        print(f"Status: {response.status}")
        # print(response.read().decode("utf-8"))
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code}")
    print(e.read().decode("utf-8"))
