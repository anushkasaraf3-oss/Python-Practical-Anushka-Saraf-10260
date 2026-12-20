# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor

import re
import string

def mask_email(value):
    if "@" not in value:
        return value
    username, domain = value.split("@", 1)
    visible = username[:1]
    return visible + "*" * max(1, len(username) - 1) + "@" + domain

def mask_phone(value):
    digits = re.sub(r"\D", "", value)
    if len(digits) < 4:
        return value
    return "*" * (len(digits) - 4) + digits[-4:]

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    print("\n===== TEXT FORENSICS REPORT =====")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Uppercase letters:", sum(ch.isupper() for ch in paragraph))
    print("Lowercase letters:", sum(ch.islower() for ch in paragraph))
    print("Digits:", sum(ch.isdigit() for ch in paragraph))
    print("Special symbols:", sum(not ch.isalnum() and not ch.isspace() for ch in paragraph))
    print("Spaces:", paragraph.count(" "))

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", reversed_words)

    print("\nMasked preview:")
    print("Email:", mask_email("anushka.saraf@example.com"))
    print("Phone:", mask_phone("9876543210"))

    rules = [
        ("At least 10 characters", len(password) >= 10),
        ("Contains uppercase and lowercase", any(c.isupper() for c in password) and any(c.islower() for c in password)),
        ("Contains a digit", any(c.isdigit() for c in password)),
        ("Contains a symbol", any(c in string.punctuation for c in password)),
        ("Contains no spaces", not any(c.isspace() for c in password)),
    ]
    print("\n===== PASSWORD POLICY =====")
    for description, passed in rules:
        print(f"{description}: {'PASS' if passed else 'FAIL'}")
    score = sum(passed for _, passed in rules)
    print(f"Password strength: {score}/5")
    if score == 5:
        print("Strength: Strong")
    elif score >= 3:
        print("Strength: Moderate")
    else:
        print("Strength: Weak")

if __name__ == "__main__":
    main()
