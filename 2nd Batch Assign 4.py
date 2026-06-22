# Function to validate username and password
def validate_credentials(username, password):
    results = {
        "username_valid": True,
        "password_valid": True,
        "errors": []
    }

    # -------------------------
    # Username Validation
    # -------------------------
    if len(username) < 6:
        results["username_valid"] = False
        results["errors"].append(
            "Username must be at least 6 characters long."
        )

    if " " in username:
        results["username_valid"] = False
        results["errors"].append(
            "Username must not contain spaces."
        )

    if not username:
        results["username_valid"] = False
        results["errors"].append(
            "Username cannot be empty."
        )
    else:
        if not username[0].isalpha():
            results["username_valid"] = False
            results["errors"].append(
                "Username must start with a letter."
            )

    # -------------------------
    # Password Validation
    # -------------------------
    uppercase = 0
    lowercase = 0
    digits = 0
    special = 0

    special_chars = "!@#$%^&*()-_=+[]{}|\\:;\"'<>,.?/"

    for char in password:
        if char.isupper():
            uppercase += 1
        else:
            if char.islower():
                lowercase += 1
            else:
                if char.isdigit():
                    digits += 1
                else:
                    if char in special_chars:
                        special += 1

    if len(password) < 8:
        results["password_valid"] = False
        results["errors"].append(
            "Password must be at least 8 characters long."
        )

    if uppercase == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password must contain at least one uppercase letter."
        )

    if lowercase == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password must contain at least one lowercase letter."
        )

    if digits == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password must contain at least one digit."
        )

    if special == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password must contain at least one special character."
        )

    return results


# Function to generate password improvement suggestions
def generate_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append(
            "Increase password length to at least 8 characters."
        )

    if not any(c.isupper() for c in password):
        suggestions.append(
            "Add at least one uppercase letter."
        )

    if not any(c.islower() for c in password):
        suggestions.append(
            "Add at least one lowercase letter."
        )

    if not any(c.isdigit() for c in password):
        suggestions.append(
            "Add at least one number."
        )

    if not any(not c.isalnum() for c in password):
        suggestions.append(
            "Add at least one special character."
        )

    if not suggestions:
        suggestions.append(
            "Password is strong. No improvements needed."
        )

    return suggestions


# ---------------------------------
# Test Cases (6 Different Inputs)
# ---------------------------------
test_cases = [
    ("john", "abc123"),          # Invalid username and password
    ("123john", "Password1!"),   # Username starts with digit
    ("john doe", "Password1!"),  # Username contains space
    ("Michael", "password1!"),   # Missing uppercase
    ("David01", "PASSWORD1!"),   # Missing lowercase
    ("Wisdom99", "StrongP@ss1"),
    ("RAPHAEL", "gracespeaks@@") # Fully valid
]

for i, (username, password) in enumerate(test_cases, start=1):
    print(f"\n{'=' * 50}")
    print(f"TEST CASE {i}")
    print(f"Username: {username}")
    print(f"Password: {password}")

    result = validate_credentials(username, password)

    print("\nValidation Result:")
    print(result)

    print("\nSuggestions:")
    for suggestion in generate_suggestions(password):
        print("-", suggestion)