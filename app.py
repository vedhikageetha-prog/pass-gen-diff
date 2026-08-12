import secrets
import string


def generate_password(length, use_upper, use_lower, use_numbers, use_symbols):
    characters = ""

    if use_upper:
        characters += string.ascii_uppercase

    if use_lower:
        characters += string.ascii_lowercase

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += "!@#$%^&*"

    if not characters:
        return None

    password = ""

    for _ in range(length):
        password += secrets.choice(characters)

    return password


while True:

    print("\n===== RANDOM PASSWORD GENERATOR =====")

    try:
        length = int(input("Enter password length (minimum 8): "))

        if length < 8:
            print("❌ Password must contain at least 8 characters.")
            continue

    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    print("\nChoose character types:")
    print("1. Uppercase letters")
    print("2. Lowercase letters")
    print("3. Numbers")
    print("4. Symbols")

    use_upper = input("Include uppercase? (y/n): ").lower() == "y"
    use_lower = input("Include lowercase? (y/n): ").lower() == "y"
    use_numbers = input("Include numbers? (y/n): ").lower() == "y"
    use_symbols = input("Include symbols? (y/n): ").lower() == "y"

    if not any([use_upper, use_lower, use_numbers, use_symbols]):
        print("❌ Select at least one character type.")
        continue

    password = generate_password(
        length,
        use_upper,
        use_lower,
        use_numbers,
        use_symbols
    )

    print("\n✅ Generated Password:")
    print(password)

    again = input("\nGenerate another password? (y/n): ")

    if again.lower() != "y":
        print("Thank you!")
        break