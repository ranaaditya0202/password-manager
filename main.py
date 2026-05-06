from password_manager import *

def main():

    while True:
        print("\n======= PASSWORD MANAGER =======")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_password()

        elif choice == "2":
            view_passwords()

        elif choice == "3":
            print("Exiting Password Manager...")
            break

        else:
            print("Invalid choice!")

main()