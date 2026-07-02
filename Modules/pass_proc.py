import bcrypt
import getpass

def has_pass(passwd):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(passwd.encode(), salt)
    return hashed

if __name__ == "__main__":
    password = getpass.getpass("Enter a Password")
    print(f"Hashed password : {has_pass(password)}")