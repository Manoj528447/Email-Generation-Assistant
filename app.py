from main import generate_email_model_A

def get_user_input():
    intent = input("Enter intent: ")

    print("\nEnter key facts (type 'done' to finish):")
    facts = []
    while True:
        fact = input("- ")
        if fact.lower() == "done":
            break
        facts.append(fact)

    tone = input("\nEnter tone (formal, casual, urgent, empathetic): ")

    return intent, facts, tone


if __name__ == "__main__":
    intent, facts, tone = get_user_input()

    print("\nGenerating email...\n")

    email = generate_email_model_A(intent, facts, tone)

    print("===== GENERATED EMAIL =====\n")
    print(email)
