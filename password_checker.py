#The program needs to check 5 things about a password:

#Length (8+ characters = good)
#Has uppercase letters (A-Z)
#Has lowercase letters (a-z)
#Has numbers (0-9)
#Has special characters (!@#$%^&*)

import re

password = input("Enter your password: ")
score = 0
feedback = []
if len(password) > 8:
    score += 1
else:
    feedback.append("Use at least 8 characters")

if re.search(r'[A-Z]',password):
    score += 1
else:
    feedback.append("Add uppercase letters")
if re.search(r'[a-z]',password):
    score += 1
else:
    feedback.append("Add lowercase letters")
if re.search(r'[0-9]',password):
    score += 1
else:
    feedback.append("Add numbers")
if re.search(r'[!@#$%^&*]',password):
    score += 1
else:
    feedback.append("Add special characters (!@#$%^&*)")
if score == 5:
    strength = "Strong"
elif score >= 3:
    strength = "Medium"
else:
    strength = "Weak"

print(f"\nPassword strength: {strength} ({score}/5)")

if feedback:
    print("To improve")
    for tip in feedback:
        print(f" -{tip}")
        

