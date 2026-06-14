#security.py : Used for security i.e password strength, password hashing, and otp generator.

import re
import secrets
import bcrypt


#Password Hashing:
def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password, stored_hash):
    return bcrypt.checkpw(password.encode(), stored_hash.encode())

#Checking password strength:
Common_passwords = {"password", "123456", "qwerty", "abc123", "password1", "letmein", "welcome", "admin","p@ssw0rd"}
 
def check_password_strength(password):
    if len(password) < 10:
        return False, "Weak Password: 10 characters required"
    if password.lower() in Common_passwords:
        return False, "Weak: Do not use a common password."
    if not re.search(r"[A-Z]", password):
        return False, "Weak: Missing uppercase letters"
    if not re.search(r"[a-z]", password):
        return False, "Weak: Missing lowercase letters"
    if not re.search(r"[0-9]", password):
        return False, " Weak: Missing numbers"
    if not re.search(r"[^a-zA-Z0-9]", password):
        return False, " Weak: Missing special character (e.g. ! @ # $)"
    return True, "Valid password"


#OTP Generator:
def generate_otp():
    return str(secrets.randbelow(9000) + 1000) # Generates a 4-digit otp for better security purpose.

# Input Validation:
def validate_username(username):
    if not re.fullmatch(r"[A-Za-z0-9_\-]{3,32}", username):
        return False, "Username must be 3-32 characters: letters, digits, _ or - only."
    return True, ""

def validate_email(email):
    if not re.fullmatch(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}", email.strip()):
        return False, "Invalid email address."
    return True, ""