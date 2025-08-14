import os, requests

OPENAI_URL = 'https://api.openai.com/v1/chat/completions'

def chat_with_openai(api_key: str, messages):
    if not api_key:
        return None
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    body = {
        'model': 'gpt-4o-mini',
        'messages': messages,
        'temperature': 0.7
    }
    resp = requests.post(OPENAI_URL, headers=headers, json=body, timeout=30)
    if resp.status_code != 200:
        raise RuntimeError(f'OpenAI error {resp.status_code}: {resp.text}')
    data = resp.json()
    return (data.get('choices') or [{}])[0].get('message', {}).get('content', '')
