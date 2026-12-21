# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 1
# Question: 1.2

import re

# Accept paragraph and password
paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = re.findall(r'[.!?]+', paragraph)

print("\n===== TEXT ANALYSIS REPORT =====")
print("Word Count:", len(words))
print("Sentence Count:", len(sentences))

# Character breakdown
upper = sum(1 for ch in paragraph if ch.isupper())
lower = sum(1 for ch in paragraph if ch.islower())
digits = sum(1 for ch in paragraph if ch.isdigit())
spaces = sum(1 for ch in paragraph if ch.isspace())
special = sum(1 for ch in paragraph
              if not ch.isalnum() and not ch.isspace())

print("\nCharacter Breakdown:")
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Find palindrome words
print("\nPalindrome Words:")
found = False

for word in words:
    clean = re.sub(r'[^a-zA-Z0-9]', '', word).lower()

    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)
        found = True

if not found:
    print("No palindrome words found.")

# Reverse words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Mask email addresses
def mask_email(match):
    email = match.group()
    name, domain = email.split("@")
    return name[0] + "*" * (len(name) - 1) + "@" + domain

masked = re.sub(
    r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
    mask_email,
    paragraph
)

# Mask 10-digit phone numbers
masked = re.sub(r'\b\d{10}\b', 'XXXXXX' + 'XXXX', masked)

print("\n\nMasked Preview:")
print(masked)

# Password security checking
print("\n===== PASSWORD SECURITY REPORT =====")

score = 0

rules = [
    (len(password) >= 10, "Length at least 10"),
    (any(ch.isupper() for ch in password) and
     any(ch.islower() for ch in password), "Mixed case"),
    (any(ch.isdigit() for ch in password), "Contains digit"),
    (any(not ch.isalnum() and not ch.isspace()
         for ch in password), "Contains symbol"),
    (not any(ch.isspace() for ch in password), "No spaces")
]

for valid, message in rules:
    if valid:
        print(message, ": Passed")
        score += 1
    else:
        print(message, ": Failed")

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Very Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")