
# Random Password Generator
# Project 3 - DecodeLabs

import secrets
import string

print("=" * 45)
print("       RANDOM PASSWORD GENERATOR")
print("=" * 45)

# Get password length from user
try:
    length = int(input("\nEnter password length: "))

    if length < 8:
        print("Password length must be at least 8 characters.")

    else:
        # Character sets
        letters = string.ascii_letters
        numbers = string.digits
        symbols = string.punctuation

        # Ensure at least one character from each category
        password = [
            secrets.choice(letters),
            secrets.choice(numbers),
            secrets.choice(symbols)
        ]

        # Combine all character sets
        all_characters = letters + numbers + symbols

        # Generate remaining characters
        for i in range(length - 3):
            password.append(secrets.choice(all_characters))

        # Shuffle password characters securely
        secrets.SystemRandom().shuffle(password)

        # Convert list into string
        final_password = "".join(password)

        # Display generated password
        print("\nYour Generated Password:")
        print(final_password)

        print("\nPassword generated successfully!")

except ValueError:
    print("Invalid input! Please enter a valid number.")

print("\nThank you for using Password Generator!")
print("=" * 45)