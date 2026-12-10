passwordFile = open("SecretPasswordFile.txt")
secret_password = passwordFile.read()
password = input("Enter your password: ")
if password == secret_password:
    print("Access granted")
else:
    print("Wrong password - try again")