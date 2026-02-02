import random
import string
import os

#GENERATE RANDOM PASSWORD---------------------------------------------------------------------------
def generate_password(length=8):
    letters = string.ascii_letters   
    digits = string.digits           
    symbols = "!@#$%&*?"

    all_chars = letters + digits + symbols

    password = ""
    for i in range(length):
        password += random.choice(all_chars)

    return password

pwd = generate_password()
print("Your Password:", pwd)

#CHECK PASSWORD STRENGTH-------------------------------------------------------------------------------

def check_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.islower() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in "!@#$%&*?" for c in password):
        strength += 1

    if strength == 5:
        return "Very Strong"
    elif strength >= 3:
        return "Strong "
    else:
        return "Weak"

print("Strength:", check_strength(pwd))

#COUNT CHARACTER USED IN PASSWORD------------------------------------------------------------------------

def count_characters(password):
    upper = 0
    lower = 0
    digits = 0
    symbols = 0

    for ch in password:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        else:
            symbols += 1

    return upper, lower, digits, symbols

#GIVE A STRENGTH SCORE USING MATH-------------------------------------------------------------------------------

password = input("Enter your password: ")

u, l, d, s = count_characters(password)

print("Uppercase letters:", u)
print("Lowercase letters:", l)
print("Digits:", d)
print("Symbols:", s)
def password_score(password):
    score = 0

    # Length score
    if len(password) >= 8:
        score += 2

    # Uppercase score
    if any(c.isupper() for c in password):
        score += 2

    # Lowercase score
    if any(c.islower() for c in password):
        score += 2

    # Digit score
    if any(c.isdigit() for c in password):
        score += 2

    # Symbol score
    if any(c in "!@#$%^&*?/" for c in password):
        score += 2

    return score


pwd = input("Enter password: ")
print("Strength Score:", password_score(pwd), "/ 10")



#SAVE THE RESULT IN A FILE USING OS

def save_result(text):
    folder = "results"

    
    if not os.path.exists(folder):
        os.mkdir(folder)

    # File path
    file_path = os.path.join(folder, "password_result.txt")

    # Write to file
    with open(file_path, "w") as file:
        file.write(text)

    print("Result saved in:", file_path)




    
    
    
