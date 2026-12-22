
import getpass


def check_length(password):
    return len(password) >= 12


def check_lowercase(password):
    return any(char.islower() for char in password)


def check_uppercase(password):
    return any(char.isupper() for char in password)


def check_digits(password):
    return any(char.isdigit() for char in password)


def check_symbols(password):
    return any(not char.isalnum() for char in password)


def check_password(password):
    rules = {
        "At least 12 characters": check_length(password),
        "Lowercase letter": check_lowercase(password),
        "Uppercase letter": check_uppercase(password),
        "Number": check_digits(password),
        "Special symbol": check_symbols(password)
    }

    score = sum(rules.values())

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, rules


def main():
    print("=" * 40)
    print("       PASSGUARD SECURITY TOOL")
    print("       Password Strength Checker")
    print("=" * 40)

    password = getpass.getpass("Enter a sample password: ")

    score, strength, rules = check_password(password)

    print("\nPassword Analysis")
    print("-" * 40)

    print(f"Strength: {strength}")
    print(f"Score: {score}/5")

    print("\nSecurity Recommendations:")

    for rule, passed in rules.items():
        if passed:
            print(f"[PASS] {rule}")
        else:
            print(f"[FAIL] Add: {rule}")

    print("\nPassword itself is not displayed or saved.")


if __name__ == "__main__":
    main()
