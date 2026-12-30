import secrets
import string

def generate_password(length: int, use_symbols: bool = True) -> str:
    if length < 8:
        raise ValueError("Password length must be at least 8 characters.")

    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+?"

                                                                      
    required = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
    ]
    if use_symbols:
        required.append(secrets.choice("!@#$%^&*()-_=+?"))

    remaining = [secrets.choice(alphabet) for _ in range(length - len(required))]
    password = required + remaining
    secrets.SystemRandom().shuffle(password)
    return "".join(password)

def main():
    try:
        length = int(input("Password length (8 or more): "))
        symbols = input("Include symbols? (y/n): ").strip().lower() != "n"
        print("Generated password:", generate_password(length, symbols))
    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()
