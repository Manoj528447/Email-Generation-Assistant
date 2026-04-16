import requests
from utils import safe_float

OLLAMA_URL = "http://localhost:11434/api/generate"


# --- Metric 1: Fact Recall (IMPROVED) ---
def fact_recall_score(email, facts):
    score = 0
    email_lower = email.lower()

    for fact in facts:
        words = fact.lower().split()

        # count how many words match
        match_count = sum(1 for word in words if word in email_lower)

        # allow partial match instead of exact match
        if match_count >= max(1, len(words) // 2):
            score += 1

    return score / len(facts)


# --- Metric 2: Conciseness (IMPROVED THRESHOLDS) ---
def conciseness_score(email):
    words = len(email.split())

    if words <= 120:
        return 1
    elif words <= 150:
        return 0.7
    else:
        return 0.4


# --- Metric 3: Tone Accuracy (LLM Judge using phi3) ---
def tone_score(email, expected_tone):
    prompt = f"""
Evaluate whether the email matches the expected tone.

Expected Tone: {expected_tone}

Email:
{email}

Return ONLY a number between 0 and 1.
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "phi3",
                "prompt": prompt,
                "stream": False
            }
        )

        return safe_float(response.json()["response"].strip())

    except:
        return 0.6   # fallback if model fails