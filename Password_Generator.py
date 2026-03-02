import random

def generate_password(length):
    # If length is less than 8, set it to 8
    if length < 8:
        print("Length too short, setting to 8.")
        length = 8

    # Define character groups
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits = "0123456789"
    symbols = "!@#$%^&*()"

    # Make sure password has at least one from each group
    password = []
    password.append(random.choice(lowercase))
    password.append(random.choice(uppercase))
    password.append(random.choice(digits))
    password.append(random.choice(symbols))

    # Combine all characters
    all_chars = lowercase + uppercase + digits + symbols

    # Add remaining random characters
    for _ in range(length - 4):
        password.append(random.choice(all_chars))

    # Shuffle to mix characters
    random.shuffle(password)

    # Convert list to string
    return "".join(password)


# Main program
try:
    user_input = input("Enter password length: ")
    length = int(user_input)

    new_password = generate_password(length)
    print("Generated Password:", new_password)

except ValueError:
    print("Please enter a valid number.")