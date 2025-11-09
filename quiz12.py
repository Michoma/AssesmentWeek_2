#Login Attempts (while loop)

# Set maximum login attempts
max_attempts = 3
attempts = 0

# Correct password
correct_password = "pass123"

# Loop for login attempts
while attempts < max_attempts:
    password = input("Enter your password: ")
    if password == correct_password:
        print("Access granted")
        break  # Stop the loop if password is correct
    else:
        attempts += 1
        if attempts < max_attempts:
            print("Wrong password, try again")
        else:
            print("Account locked.")
