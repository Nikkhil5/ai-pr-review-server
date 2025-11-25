import os
import requests

def ai_code_review(diff_text):
    prep_api_key = os.getenv("PREP_API_KEY")
    endpoint = "https://api.perplexity.ai/chat/completions"

    prompt = f"Review this Pull Request diff, comment on code quality and possible improvements:\n{diff_text[:500]}"

    headers = {
        "Authorization": f"Bearer {prep_api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "pplx-7b-chat",   # ya jo bhi model tum use karna chaho
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(endpoint, json=payload, headers=headers)
    if response.status_code == 200:
        data = response.json()
        # Perplexity ka response structure dekh ke parse karo
        return data["choices"][0]["message"]["content"]
    else:
        print("AI Review Error:", response.text)
        return "AI review failed!"
