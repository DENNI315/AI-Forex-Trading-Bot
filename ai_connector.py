import os
import requests


def ask_grok(prompt):
    api_key = os.getenv("GROK_API_KEY")

    if not api_key:
        return "Grok API key not configured"

    url = "https://api.x.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "grok-3",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    response = requests.post(
        url, headers=headers, json=payload, timeout=30
    )
    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]


def ask_claude(prompt):
    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
        return "Claude API key not configured"

    url = "https://api.anthropic.com/v1/messages"

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json"
    }

    payload = {
        "model": "claude-3-5-sonnet-20241022",
        "max_tokens": 500,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(
        url, headers=headers, json=payload, timeout=30
    )
    response.raise_for_status()

    return response.json()["content"][0]["text"]
