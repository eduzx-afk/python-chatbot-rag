from config import model_name, model_url
import requests

def build_payload(msg: str) -> dict:
    return {
        "model": model_name,
        "messages": [
            {
                "role": "user",
                "content": msg
            }
        ],
        "stream": False
    }

def call_llm(payload: dict) -> dict:
    response = requests.post(model_url, json=payload)

    if response.status_code != 200:
        return {
            "Error": response.status_code,
            "Details": response.text
        }
    
    data = response.json()
    return {
        "response": data["message"]["content"]
    }
