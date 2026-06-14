# main.py - Runs the authentication system
 
import registration
import database as db
from logs import log_action
 
#Option Menu
def main():
    while True:
        print("\n---===== Secure Fintech Authentication System =====---")
        print("1. Register")
        print("2. Login")
        print("3. Recover Account")
        print("4. Check Data Integrity")
        print("5. Exit")
 
        choice = input("\nChoose option: ")
 
        if choice == "1":
            registration.register()
 
        elif choice == "2":
            user = registration.login()
 
            if user:
                while True:
                    print(f"\n---== User Menu ({user}) ==---")
                    print("1. Update Password")
                    print("2. Logout")
 
                    sub = input("\nChoose option: ")
 
                    if sub == "1":
                        registration.update_password(user)
 
                    elif sub == "2":
                        log_action("LOGOUT", user, "User logged out")
                        print("  Logged out.")
                        break
 
                    else:
                        print("Invalid option.")
 
        elif choice == "3":
            registration.recover_account()
 
        elif choice == "4":
            print("\n---== Data Integrity Check ==---")
            db.check_integrity()
 
        elif choice == "5":
            print("\nSee you soon!")
            break
 
        else:
            print("Invalid option. Please enter 1-5.")
 
 
main()