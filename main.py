import os
from cryptography.fernet import Fernet

def write_key():
    if not os.path.exists("key.key"):
        key = Fernet.generate_key()
        with open("key.key", "wb") as f:
            f.write(key)
        
def load_key():
    with open("key.key", "rb") as f:
        key = f.read()
    return key

write_key()
key = load_key()
f = Fernet(key)

def add():
    login = input("Введите логин:")
    password = input("Введите пароль:")
    encrypted_password = f.encrypt(password.encode()).decode()

    with open("passwords.txt", "a") as file:
        file.write(f"{login} | {encrypted_password}\n")
    print("Пароль добавлен")


def view():
    with open("passwords.txt", "r") as file:
        for line in file:
            line = line.rstrip()
            login, encrypted_password = line.split(" | ")
            decrypted_password = f.decrypt(encrypted_password.encode()).decode()
            print(f"Логин: {login} | Пароль: {decrypted_password}")


def main():
    while True:
        choice = input("Хотите добавить новый пароль или посмотреть уже существующие? 1. Посмотреть, 2. Добавить, 3. Выйти: ")
        
        if choice == "1":
            view()
        
        elif choice == "2":
            add()
        elif choice == "3":
            print("До свидания")
            break
        else:
            print("Неверный выбор. Попробуйте снова.\n")

if __name__ == "__main__":
    main()
        





