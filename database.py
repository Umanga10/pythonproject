# database.py : Used for Saving and loading user data, handling lockout and integrity check 
#Users are saved in users.json and Hash values are saved in users.hash.
 
import os
import json
import hashlib
import time

FILE      = "users.json"
HASH_FILE = "users.hash"
MAX_ATTEMPTS = 5
LOCKOUT_TIME = 600 #After 5 wrong attempts the login is blocked for 600 seconds i.e 10 minutes.


# Load and Save credentials: 
def load_users():
    if not os.path.exists(FILE): #Checking for users.json file
        print("Error finding file.")
        return {}
    try:
        with open(FILE, "r") as f: #Opening users.json file for reading
            return json.load(f)
    except Exception: #If the file is corrupt returns empty
        print("Corrupted file")
        return {}
def save_users(users):
    data = json.dumps(users, indent=4)
    with open(FILE, "w") as f: #Opening users.json file for writing
        f.write(data)
    with open(HASH_FILE, "w") as f:
        f.write(hashlib.sha256(data.encode()).hexdigest()) #Saving new hash value of the file everytime it is written to preserve integrity

#Checking weather the file has been tampered or not to preserve integrity.
def check_integrity():
    if not os.path.exists(FILE) or not os.path.exists(HASH_FILE):
        print(" No data file or hash file found.")
        return
    with open(FILE, "r") as f:
        current_hash = hashlib.sha256(f.read().encode()).hexdigest()
    with open(HASH_FILE, "r") as f:
        expected_hash = f.read().strip()
    if current_hash == expected_hash:
        print("  Data integrity verified")
    else:
        print(" Integrity failed: file may have been tampered.")

#function to check if the account is locked or not and if so how long.
def is_locked(username):
    users     = load_users()
    if username not in users:
        return False, 0       
    remaining = users[username].get("locked_until", 0) - time.time()
    return (True, remaining) if remaining > 0 else (False, 0)

#Counts the tally of wrong attempts while entering username and password.
def increment_failures(username):
    users = load_users()
    if username not in users:
        return 0
    count = users[username].get("failed_attempts", 0) + 1
    users[username]["failed_attempts"] = count
    if count >= MAX_ATTEMPTS:
        users[username]["locked_until"] = time.time() + LOCKOUT_TIME
    save_users(users)
    return count

#Reseting the count after a succesful login
def reset_failures(username):
    users = load_users()
    if username in users:
        users[username]["failed_attempts"] = 0  # clear the counter
        users[username]["locked_until"]    = 0  # clear the lockout
        save_users(users)