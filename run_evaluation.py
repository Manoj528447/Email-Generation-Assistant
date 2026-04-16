import pandas as pd
from main import generate_email_model_A, generate_email_model_B
from test_data import test_cases
from evaluation import fact_recall_score, conciseness_score, tone_score

results = []

print("\n===== METRIC DEFINITIONS =====")

print("""
1. Fact Recall:
Measures how many input facts are included in the generated email.
Score = (# facts present / total facts)

2. Tone Accuracy:
Uses an LLM to evaluate if the generated email matches the expected tone.
Score between 0 and 1.

3. Conciseness:
Measures email length efficiency.
Shorter, clear emails score higher.
""")

# --- Run Evaluation ---
for case in test_cases:
    print(f"\nProcessing: {case['intent']}")

    # --- Model A (phi3) ---
    generated_A = generate_email_model_A(case["intent"], case["facts"], case["tone"])
    A_fact = fact_recall_score(generated_A, case["facts"])
    A_tone = tone_score(generated_A, case["tone"])
    A_concise = conciseness_score(generated_A)

    # --- Model B (tinyllama) ---
    generated_B = generate_email_model_B(case["intent"], case["facts"], case["tone"])
    B_fact = fact_recall_score(generated_B, case["facts"])
    B_tone = tone_score(generated_B, case["tone"])
    B_concise = conciseness_score(generated_B)

    results.append({
        "intent": case["intent"],

        # Model A (phi3)
        "ModelA_fact": A_fact,
        "ModelA_tone": A_tone,
        "ModelA_concise": A_concise,

        # Model B (tinyllama)
        "ModelB_fact": B_fact,
        "ModelB_tone": B_tone,
        "ModelB_concise": B_concise,

        # Emails
        "ModelA_email": generated_A,
        "ModelB_email": generated_B
    })

# --- Convert to DataFrame ---
df = pd.DataFrame(results)

# --- Save Results ---
df.to_csv("results.csv", index=False)

# --- Print Results ---
print("\n===== AVERAGE SCORES =====")

print("\nModel A (phi3):")
print("Fact Recall:", df["ModelA_fact"].mean())
print("Tone Score:", df["ModelA_tone"].mean())
print("Conciseness:", df["ModelA_concise"].mean())

print("\nModel B (tinyllama):")
print("Fact Recall:", df["ModelB_fact"].mean())
print("Tone Score:", df["ModelB_tone"].mean())
print("Conciseness:", df["ModelB_concise"].mean())

print("\nResults saved to results.csv")