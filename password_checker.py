import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    if len(password) < 6:
        remarks = "Password too short, should be at least 6 characters."
        return "Weak", remarks

    # length
    if len(password) >= 8:
        strength += 1

    # digits
    if re.search(r"\d", password):
        strength += 1

    # uppercase
    if re.search(r"[A-Z]", password):
        strength += 1

    # lowercase
    if re.search(r"[a-z]", password):
        strength += 1

    # special chars
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    if strength <= 2:
        remarks = "Password is weak. Add more variety (numbers, upper/lower, special characters)."
        return "Weak", remarks
    elif strength == 3:
        remarks = "Password is moderate. Could be stronger."
        return "Moderate", remarks
    else:
        remarks = "Strong password!"
        return "Strong", remarks


if __name__ == "__main__":
    pwd = input("Enter your password: ")
    rating, advice = check_password_strength(pwd)
    print(f"Password strength: {rating}")
    print(f"Remarks: {advice}")
