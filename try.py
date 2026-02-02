try:
    username = input("Enter your username: ")
    if username == "":
        raise ValueError("Username can't be empty.")
    print("Welcome",username)
except ValueError as e:
    print("Error:" e)
    