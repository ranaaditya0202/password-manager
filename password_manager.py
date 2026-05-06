FILE_NAME = "passwords.txt"

# Load passwords
def load_passwords():
    try:
        with open(FILE_NAME, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

# Save passwords
def save_password(entry):
    with open(FILE_NAME, "a") as file:
        file.write(entry + "\n")

# Add password
def add_password():
    website = input("Enter website name: ")
    username = input("Enter username/email: ")
    password = input("Enter password: ")

    entry = f"Website: {website} | Username: {username} | Password: {password}"

    save_password(entry)

    print("Password saved successfully!")

# View passwords
def view_passwords():
    passwords = load_passwords()

    if not passwords:
        print("No saved passwords.")
    else:
        print("\n===== SAVED PASSWORDS =====")
        for i, password in enumerate(passwords, start=1):
            print(f"{i}. {password}")