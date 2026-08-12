passwords = {}

while True:
    print("\n1. Add Password")
    print("2. View Password")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        website = input("Website: ")
        username = input("Username: ")
        password = input("Password: ")

        passwords[website] = {
            "username": username,
            "password": password
        }

        print("Password saved!")

    elif choice == "2":
        website = input("Enter website: ")

        if website in passwords:
            print("Username:", passwords[website]["username"])
            print("Password:", passwords[website]["password"])
        else:
            print("No password found")

    elif choice == "3":
        print("Exit")
        break

    else:
        print("Invalid choice")