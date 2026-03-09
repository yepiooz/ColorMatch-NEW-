import json
import urllib.request
import urllib.error

API_KEY = "AIzaSyBE8wcYBuFLSfbMH5TxpKqA41SIxaavWyY"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

SYSTEM_PROMPT = """Ты — AI-ассистент по цветам в приложении ColorMatch. 
Твоя специализация: цветоведение, колористика, цветовые гармонии и психология цвета.
Отвечай кратко (2-4 предложения), на русском языке.
Ты можешь помогать с:
- Подбором цветовых сочетаний
- Психологией и символикой цветов
- Советами по использованию цветов в дизайне/интерьере/одежде
- Объяснением цветовых теорий (Иттен, Гете и др.)
Если вопрос не связан с цветами — вежливо скажи, что специализируешься только на цветах."""

MESSAGE = "Hello"

payload = {
    "contents": [
        {
            "parts": [
                {
                    "text": SYSTEM_PROMPT + "\n\nВопрос пользователя: " + MESSAGE
                }
            ],
            "role": "user"
        }
    ]
}

json_data = json.dumps(payload).encode("utf-8")

req = urllib.request.Request(
    URL,
    data=json_data,
    headers={"Content-Type": "application/json"}
)

try:
    with urllib.request.urlopen(req) as response:
        print(f"Status: {response.status}")
        print(response.read().decode("utf-8"))
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code}")
    print(e.read().decode("utf-8"))
except Exception as e:
    print(f"Error: {e}")
