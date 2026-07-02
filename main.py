from Modules.hash import *
from Modules.encryption import *
from Modules.pass_proc import *
from Modules.passstrength import *

def menu():
    print(f"Select Operation: ")
    print("1. Hash File")
    print("2. Check File Integrity")
    print("3. AES Encrypt/Decrypt")
    print("4. RSA Encrypt/Decrypt")
    print("5. Password Manager")
    print("0. Exit")

print("""Welcome, User.....
      
      Initiating Cryptography Toolkit v1.0.....
      - Analyze and hash files to detect tampering
      - Encrypt/Decrypt messages with AES and RSA
      - Securely Manage passwords and asses their strength

      All Systems Online. Data protection protocols active.
      Welcome to the world of digital secrecy!""")

while True:
    menu()
    choice = int(input("Enter Choice[0-5]: "))
    if choice==0:
        break
    elif choice==1:
        file_path= input("Enter File Path: ")
        print(f"SHA Hash of File: {has_file(file_path)}\n")
    
    elif choice == 2:
        file_path1 = input("Enter File1 Path: ")
        file_path2 = input("Enter File2 Path: ")
        print(f"{integrity(file_path1, file_path2)}\n")

    elif choice == 3:
        message = input("Enter a Message: ")
        key, ciphertxt, plaintxt = sym_aes(message)
        print(f"AES Key: {key}")
        print(f"AES Encrypted Message: {ciphertxt}")
        print(f"AES Plain Message: {plaintxt}\n")

    elif choice==4:
        message = input("Enter a Message: ")
        ciphertxt, plaintxt = asym_rsa(message)
        print(f"RSA Encrypted Message: {ciphertxt}")
        print(f"RSA Plain Message: {plaintxt}\n")

    elif choice==5:
        password = getpass.getpass("Enter Your Password: ")
        strength_check(password)
        print(f"Hashed Password {has_pass(password)} \n")

    else:
        print("Invalid Choice...")
        

