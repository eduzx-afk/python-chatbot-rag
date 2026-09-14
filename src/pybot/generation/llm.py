import requests


class LLMError(Exception):
    def __init__(self, status_code: int, details: str):
        self.status_code = status_code
        self.details = details
        super().__init__(f"LLM call failed ({status_code}): {details}")


class LLM:
    def __init__(self, model_name, model_url):
        self.name = model_name
        self.url = model_url

    def build_payload(self, msg: str):
        return {
            "model": self.name,
            "messages": [{"role": "user", "content": msg}],
            "stream": False,
        }

    def call_llm(self, payload: dict) -> str:
        response = requests.post(self.url, json=payload)

        if response.status_code != 200:
            raise LLMError(response.status_code, response.text)

        data = response.json()
        return data["message"]["content"]
