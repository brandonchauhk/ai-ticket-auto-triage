# services/openai_client.py
from openai import OpenAI
from config import OPENAI_API_KEY

# 建立 OpenAI Client
client = OpenAI(api_key=OPENAI_API_KEY)

def call_llm(messages, model: str = "gpt-4o-mini") -> str:
    """
    封裝對 OpenAI Chat Completions API 的呼叫。

    messages: 一個 list，例如：
    [
        {"role": "system", "content": "..."},
        {"role": "user", "content": "..."}
    ]
    """
    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )
    return response.choices[0].message.content.strip()