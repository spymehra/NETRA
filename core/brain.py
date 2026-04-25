import requests

def think(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": f"You are NETRA, a cybersecurity assistant.\nUser: {prompt}",
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        return f"Offline AI Error: {str(e)}"