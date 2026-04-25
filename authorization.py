from main import load_key
from cryptography.fernet import Fernet

key = load_key()
f = Fernet(key)

def authorization(login, password, f):
    with open("passwords.txt", "r") as file:
        for line in file:
            line = line.rstrip()
            saved_login, encrypted_password = line.split(" | ")
            if saved_login == login:
                decrypted_password = f.decrypt(encrypted_password.encode()).decode()
                if decrypted_password == password:
                    return True
    return False


def main():
    while True:
        login = input("Введите логин:")
        password = input("Введите пароль:")
        if authorization(login, password, f):
            print("Авторизация успешна!")
            break
        else:
            print("Неверный логин или пароль. Попробуйте снова.\n")

if __name__ == "__main__":
    main()

