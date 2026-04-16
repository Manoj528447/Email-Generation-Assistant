import requests
from utils import build_prompt

OLLAMA_URL = "http://localhost:11434/api/generate"


# --- Model A: phi3 ---
def generate_email_model_A(intent, facts, tone):
    prompt = build_prompt(intent, facts, tone)

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


# --- Model B: tinyllama ---
def generate_email_model_B(intent, facts, tone):
    prompt = build_prompt(intent, facts, tone)

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "tinyllama",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]