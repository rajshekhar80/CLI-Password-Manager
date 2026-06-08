from cryptography.fernet import Fernet
import json
import os

KEY_FILE = "key.key"
VAULT_FILE = "vault.json"


def load_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)

    with open(KEY_FILE, "rb") as f:
        return f.read()


key = load_key()
cipher = Fernet(key)


def load_vault():
    if not os.path.exists(VAULT_FILE):
        return {}

    with open(VAULT_FILE, "r") as f:
        return json.load(f)


def save_vault(vault):
    with open(VAULT_FILE, "w") as f:
        json.dump(vault, f, indent=4)


while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Password")
    print("2. View Password")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        website = input("Website: ")
        password = input("Password: ")

        vault = load_vault()

        encrypted = cipher.encrypt(password.encode()).decode()
        vault[website] = encrypted

        save_vault(vault)

        print("Password Saved Successfully!")

    elif choice == "2":
        website = input("Website: ")

        vault = load_vault()

        if website in vault:
            decrypted = cipher.decrypt(
                vault[website].encode()
            ).decode()

            print("Password:", decrypted)
        else:
            print("Website not found!")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")