
import random
import string


# Password generation function
def generate_password(length, selected_types):

    # Combine selected character sets
    all_characters = "".join(selected_types)

    password = []

    # Guarantee at least one character from each selected type
    for character_set in selected_types:
        password.append(random.choice(character_set))

    # Fill the remaining password length
    remaining_length = length - len(password)

    for i in range(remaining_length):
        password.append(random.choice(all_characters))

    # Shuffle password characters
    random.shuffle(password)

    # Convert list into string
    final_password = "".join(password)

    return final_password


# Main program
print("===== PASSWORD GENERATOR =====")

while True:

    try:
        length = int(input("\nEnter password length (minimum 8): "))

        if length < 8:
            print("Error: Password length must be at least 8.")
            continue

        # Character type selection
        print("\nSelect character types:")

        uppercase = input("Include uppercase letters? (y/n): ").lower()
        lowercase = input("Include lowercase letters? (y/n): ").lower()
        numbers = input("Include numbers? (y/n): ").lower()
        symbols = input("Include symbols? (y/n): ").lower()

        choices = [uppercase, lowercase, numbers, symbols]

        # Validate choices
        if any(choice not in ["y", "n"] for choice in choices):
            print("Error: Please enter only y or n.")
            continue

        selected_types = []

        if uppercase == "y":
            selected_types.append(string.ascii_uppercase)

        if lowercase == "y":
            selected_types.append(string.ascii_lowercase)

        if numbers == "y":
            selected_types.append(string.digits)

        if symbols == "y":
            selected_types.append(string.punctuation)

        # Check minimum character types
        if len(selected_types) < 2:
            print("Error: Select at least two character types.")
            continue

        # Generate password
        password = generate_password(length, selected_types)

        print("\n===== GENERATED PASSWORD =====")
        print("Your password:", password)

        # Generate another password
        again = input("\nGenerate another password? (y/n): ").lower()

        if again != "y":
            print("\nThank you for using Password Generator!")
            break

    except ValueError:
        print("Error: Please enter a valid whole number.")
