username = input("Username: ")
password = input("Password: ")

if username == "admin":
    if password == "1234":
        print("Access Granted")
    else:
        print("Wrong Password")
else:
    print("Invalid Username")