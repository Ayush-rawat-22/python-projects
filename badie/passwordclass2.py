users = {
    "ayush": "ar6969",
    "riya": "ml123",
    "ravi": "sales007"
}

max_attempts = 3

username = input("Enter your username: ").lower()

if username in users:
    password = users[username]
    attempts = 0
    while attempts < max_attempts:
        entered = input("Enter your password: ")
        if entered == password:
            print(f"Welcome back, {username.capitalize()} ✅")
            break
        else:
            attempts += 1
            remaining = max_attempts - attempts
            if remaining == 1:  # special hint
                print(f"Hint: Password starts with '{password[:2]}'")
            elif remaining > 0:
                print(f"Wrong password. {remaining} attempts left.")
            else:
                print("Account locked ❌")
else:
    print("Username not found ❌")
