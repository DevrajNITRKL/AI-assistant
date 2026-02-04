import os
import requests

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def call_llm(prompt: str):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama3-70b-8192",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a planner agent. "
                    "You must output ONLY valid JSON. "
                    "If the request is unclear, assume city = Delhi and topic = technology."
                )
            },
            {"role": "user", "content": prompt}
        ],
        "temperature": 0
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:

        return """
{
  "steps": [
    { "tool": "weather", "city": "Delhi" },
    { "tool": "news", "topic": "technology" }
  ]
}
"""
