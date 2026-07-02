import re
import getpass

def strength_check(password):
    length = len(password)
    score = 0
    feedback = []

    if length >= 8:
        score += 1
    else:
        feedback.append("at least 8 characters")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("a lowercase letter")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("an uppercase letter")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("a number")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("a special character")

    print(f"Length of the Password : {length}")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    print(f"Strength : {strength}")

    if feedback:
        print("Improve it by adding: " + ", ".join(feedback))           
    else:
        print("Great password!")    

if __name__ == "__main__":
    password = getpass.getpass("Enter Your Password : ")
    strength_check(password)