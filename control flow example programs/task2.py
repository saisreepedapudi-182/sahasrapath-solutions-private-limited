username=input("enter the username:")
password=int(input("enter the password:"))
if username=="admin":
    if password==1234:
        print("Login successful")
    else:
        print("Invalid Credentials")
        