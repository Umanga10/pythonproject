# Secure Authentication System
FinTech Startup — Programming for Cybersecurity Assignment
Module: Programming for Cyber Security (UFCFGL-30-1)
Author: Umanga Acharya
Student Number: 24071100
Programming Language: Python

### Language Choice: Python
I chose Python for this project for multiple reasons. Some of the major reasons are as follows:

1) Safety: Python automaticaly allocates memory which eliminates the chances of vulnerabilities such as buffer overflows and dangling pointers that are common risks in languages like C.
2) Libraries: Python provides a vast variety of libraries such as hashlib,getpass,hmac, etc. which are very helpful in creating a secure authentication system.
3) Clarity: Python's clean syntax is important in projects like this as the code is becomes readable and understandable.
4) Input handling: The  built-in getpass module hides password input from the terminal without any low-level system calls which doesnt compromise the security.

### Project Structure:
PFC Assignment-Umanga Acharya/
```
├── main.py        
├── registration.py        
├── security.py    
├── database.py    
├── logs.py     
└── README.md      
```

These files are generated automatically when the program runs :

```
├── users.json     # Created when the first user registers
├── users.hash     # Created alongside users.json for integrity checking
└── logs.txt       # Created when the first event is logged
```

## Core Features

**1) User Registration:**
Validates username and email format, checks password strength, hashes password with bcrypt before saving.

**2) User Login:**
Verifies password with bcrypt, then requires a 4-digit OTP for two-factor authentication.

**3) Update Password:**
Verifies current password before allowing a change, enforces strength policy on the new password.

**4) Account Recovery:**
Issues a one-time OTP to reset a forgotten password without revealing if the account exists.

**5) Password Strength Checker:**
Checks length (minimum 10), common password list, uppercase, lowercase, numbers, and symbols.

**6) Input Validation:**
Username restricted to letters, digits, underscores, hyphens. Email checked for valid format.


## Advanced/Extra Features

**1) Two-Factor Authentication (OTP):**
A 4-digit secure one-time code is required after every important function in the system.

**2) Brute-Force Lockout:**
Account is locked for 10 minutes after 5 failed login attempts which prevents brute force attacks.

**3) Audit Trail:**
Every security event (successful login, login failure, register, recovery, lockout) is saved to logs.txt.

**4) Data Integrity Check:**
A SHA-256 hash of users.json is saved on every write and compared on demand to detect file tampering.

### Security Design:

**1)Password Hashing — bcrypt:**
Passwords are hashed using bcrypt, a slow and secure algorithm recommended by OWASP. This makes brute-force cracking extremely difficult.
Plaintext passwords are never stored — only the bcrypt hash is saved to users.json.

**2) Passwords Never Visible:**
getpass.getpass() is used for all password input so the password is never echoed to the terminal as you type.

**3) Lockout Function:**
Failed login attempts are counted per user in users.json.After 5 failures, the account is locked for 10 minutes.The lockout timestamp survives program restarts.

**4) OTP Security:**
Uses secrets.randbelow(), which is cryptographically secure

**5) Input Validation:**
Usernames are restricted to a safe character set using a regex whitelist — prevents special characters causing injection issues.

**6) Audit Logging:**
The system keeps logs of all the important events occured.

### Known Limitations:
OTP delivery: Printed in the terminal which is risky.

No admin functions: No admin user created all users have same functions.

### How to Run:
Step 1 — Install the required dependency:
```
pip install bcrypt
```

Step 2- Run the program:
```
python main.py
```

The users.json, users.hash and logs.txt files are created automatically after the first user registration.

### References

1. OWASP (2023). *Password Storage Cheat Sheet*. 
   https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

2. NIST (2017). *Special Publication 800-63B: Digital Identity Guidelines*. 
   https://pages.nist.gov/800-63-3/sp800-63b.html

3) bcrypt (2024). *bcrypt: Good password hashing for your software*. 
   https://pypi.org/project/bcrypt/

4) Python Software Foundation (2024). *re — Regular expression operations*. 
   https://docs.python.org/3/library/re.html


