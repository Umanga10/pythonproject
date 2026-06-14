# registration.py - Used for Register, login, update password, recover account.

import getpass
import database as db
import security
from logs import log_action

# Registration
 
def register():
    print("\n---== Register ==---")
    users = db.load_users()
 
    username = input("  Enter username: ")
    ok, err  = security.validate_username(username)
    if not ok:
        print(f"{err}")
        return
 
    if username.lower() in users: #Check for already existing username
        print("  Username already exists!")
        log_action("REGISTER_FAIL", username, "Username already taken")
        return
 
    email    = input("  Enter email: ")
    ok, err  = security.validate_email(email)
    if not ok:
        print(f"{err}")
        return
 
    password       = getpass.getpass(" Enter password: ")
    strong, msg    = security.check_password_strength(password)
    print(f"{msg}")
    if not strong:
        return
 
    confirm = getpass.getpass("Confirm password: ") #Retype password
    if password != confirm:
        print("Passwords do not match!")
        return
 
    users[username] = { #stores in dictionary format
        "password":security.hash_password(password),
        "email":email.strip().lower(),
        "failed_attempts": 0,
        "locked_until":    0,
    }
 
    db.save_users(users) #Updates users.json
    log_action("REGISTER_OK", username, "New account registered")
    print(" Registration successful!")
 
 # Login
 
def login():
    print("\n---== Login ==---")
    users = db.load_users()
 
    username = input("Enter username: ")
    locked, remaining = db.is_locked(username) #Checks if account is locked
    if locked:
        mins = int(remaining // 60)
        secs = int(remaining % 60)
        print(f"Account locked. Try again in {mins}m {secs}s.")
        log_action("RATE_LIMITED", username, "Login stopped - account locked")
        return None
 
    password = getpass.getpass("Enter password: ")
 
   
    if username not in users:
    
        log_action("LOGIN_FAIL", username, "Unknown username")
        return None
    
    
    if not security.verify_password(password, users[username]["password"]):
        count = db.increment_failures(username)
        left  = db.MAX_ATTEMPTS - count
        print(f"Invalid username or password. {left} attempt(s) left before lockout.")
        log_action("LOGIN_FAIL", username, f"Wrong password ({count} attempts)")
        return None
    
     # Second factor authentication — OTP
    otp     = security.generate_otp()
    print(f"Your OTP: {otp}")
    entered = input("  Enter your OTP: ")
 
    if entered != otp:
        db.increment_failures(username)
        print("Wrong OTP!")
        log_action("OTP_FAIL", username, "Incorrect OTP")
        return None
 
    db.reset_failures(username)
    log_action("LOGIN_OK", username, "Successful login")
    print("Login successful!")
    return username
 
 # Update Password
 
def update_password(username):
    print("\n---== Update Password ==---")
    users   = db.load_users()
 
    current= getpass.getpass("Enter current password: ")
    if not security.verify_password(current, users[username]["password"]):
        print("Current password is incorrect.")
        log_action("UPDATE_FAIL", username, "Wrong current password")
        return
 
    new_password   = getpass.getpass("Enter new password:")
    strong, msg    = security.check_password_strength(new_password)
    print(f"  {msg}")
    if not strong:
        return
 
    if current == new_password:
        print("New password must be different.")
        return
 
    confirm = getpass.getpass("Confirm new password:")
    if new_password != confirm:
        print("Passwords do not match!")
        return
 
    users[username]["password"] = security.hash_password(new_password)
    db.save_users(users)
    log_action("PASSWORD_CHANGE", username, "Password has been updated")
    print("Password updated successfully!")

# Recover Account
 
def recover_account():
    print("\n---== Account Recovery ==---")
    users = db.load_users()
 
    username = input("Enter username: ")
 
    # Same message whether account exists or not for security purpose.
    if username not in users:
        print("If that account exists, an OTP has been sent.")
        log_action("RECOVERY_FAIL", username, "Unknown account")
        return
 
    otp     = security.generate_otp()
    print(f"Recovery OTP: {otp}")
    entered = input("Enter OTP: ")
 
    if entered != otp:
        print("Wrong OTP!")
        log_action("RECOVERY_FAIL", username, "Wrong recovery OTP")
        return
 
    new_password   = getpass.getpass("Enter new password: ")
    strong, msg    = security.check_password_strength(new_password)
    print(f" {msg}")
    if not strong:
        return
 
    confirm = getpass.getpass("Confirm new password: ")
    if new_password != confirm:
        print("Passwords do not match!")
        return
 
    users[username]["password"] = security.hash_password(new_password)
    db.reset_failures(username)
    db.save_users(users)
    log_action("RECOVERY_OK", username, "Account recovered")
    print("Account recovered successfully!")