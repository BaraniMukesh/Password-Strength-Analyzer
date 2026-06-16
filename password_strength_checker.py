import re
import random
import string

PASSWORD_HISTORY_FILE = "old_passwords.txt"

def load_old_passwords():
    try:
        with open(PASSWORD_HISTORY_FILE, "r") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []

def save_password(password):
    with open(PASSWORD_HISTORY_FILE, "a") as file:
        file.write(password + "\n")

def password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[!@#$%^&*()_+=\-{}[\]:;'<>,.?/]", password):
        score += 1

    if score == 5:
        return "Very Strong"
    elif score == 4:
        return "Strong"
    elif score == 3:
        return "Medium"
    elif score == 2:
        return "Weak"
    else:
        return "Very Weak"

def generate_strong_password():
    chars = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        "!@#$%^&*"
    )

    return ''.join(random.choice(chars) for _ in range(12))

password = input("Enter Password: ")

old_passwords = load_old_passwords()

if password in old_passwords:
    print("\n⚠ Password was used before.")
else:
    print("\n✓ Password is new.")

strength = password_strength(password)

print("Strength:", strength)

if strength in ["Weak", "Very Weak", "Medium"]:
    print("Suggested Password:", generate_strong_password())

save_password(password)
