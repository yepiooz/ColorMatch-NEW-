import requests
import json

api_key = "AIzaSyBE8wcYBuFLSfbMH5TxpKqA41SIxaavWyY"
url_template = "https://generativelanguage.googleapis.com/{version}/models/{model}:generateContent?key={key}"

models = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-1.5-flash",
    "gemini-flash-latest"
]

versions = ["v1beta", "v1"]

payload = {
    "contents": [
        {
            "parts": [
                {
                    "text": "Hello, are you working?"
                }
            ],
            "role": "user"
        }
    ]
}

headers = {
    "Content-Type": "application/json"
}

for version in versions:
    for model in models:
        url = url_template.format(version=version, model=model, key=api_key)
        try:
            response = requests.post(url, headers=headers, json=payload)
            print(f"Testing {version}/{model} -> {response.status_code}")
            if response.status_code != 200:
                print(response.text)
        except Exception as e:
            print(f"Error testing {version}/{model}: {e}")

