import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8: score += 1
    else: feedback.append("- Password is too short (Min 8 chars).")

    if re.search(r"[A-Z]", password): score += 1
    else: feedback.append("- Add an uppercase letter (A-Z).")

    if re.search(r"[a-z]", password): score += 1
    else: feedback.append("- Add a lowercase letter (a-z).")

    if re.search(r"\d", password): score += 1
    else: feedback.append("- Add a number (0-9).")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): score += 1
    else: feedback.append("- Add a special character (@, #, $, etc.).")

    print("\n--- RESULTS ---")
    if score <= 2: rating = "WEAK ❌"
    elif score <= 4: rating = "MEDIUM ⚠️"
    else: rating = "STRONG ✅"

    print(f"Score: {score}/5 | Rating: {rating}")
    for note in feedback: print(note)
    print("-" * 30)

def main():
    print("=== CYBERSECURITY PASSWORD CHECKER ===")
    print("(Type 'exit' to quit the program)")
    
    while True:
        user_pwd = input("\nEnter a password to test: ")
        
        if user_pwd.lower() == 'exit':
            print("Exiting...")
            break
            
        check_password_strength(user_pwd)

if __name__ == "__main__":
    main()