def check_password(password):
    errors = []

    if len(password) < 8:
        errors.append("too short")

    if not any(char.isdigit() for char in password):
        errors.append("no digit")

    if not any(char.isupper() for char in password):
        errors.append("no uppercase")

    if not any(not char.isalnum() for char in password):
        errors.append("no special character")

    if errors:
        return "Weak: " + ", ".join(errors)
    else:
        return "Strong"