"""reset.py - password reset with OTP for Pharmacy customers."""
import hashlib
import random

FILE = "pharmacy.txt"      # each line: mobile,name,password_hash
MAX_OTP_TRIES = 3


# ---------- file handling ----------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def load_customers():
    """Read pharmacy.txt and return a dict {mobile: [name, password_hash]}."""
    customers = {}
    with open(FILE, "r") as f:
        for line in f:
            line = line.strip()
            if line:
                mobile, name, pw_hash = line.split(",")
                customers[mobile] = [name, pw_hash]
    return customers


def save_customers(customers):
    with open(FILE, "w") as f:
        for mobile, (name, pw_hash) in customers.items():
            f.write(f"{mobile},{name},{pw_hash}\n")


# ---------- validation ----------
def valid_mobile(mobile):
    """10 digits, starting with 6-9 (Indian mobile number)."""
    return mobile.isdigit() and len(mobile) == 10 and mobile[0] in "6789"


def password_problem(new_password, old_hash):
    """Return a message if the password is weak/unacceptable, else None."""
    if len(new_password) < 8:
        return "Password must have at least 8 characters."
    if not any(ch.isdigit() for ch in new_password):
        return "Password must contain at least one digit."
    if hash_password(new_password) == old_hash:
        return "New password must be different from the old password."
    return None


# ---------- OTP ----------
def generate_otp():
    return str(random.randint(100000, 999999))     # 6-digit OTP


def verify_otp(otp):
    """Ask the user for the OTP. It is valid for one use and 3 tries only."""
    for attempt in range(1, MAX_OTP_TRIES + 1):
        entered = input("Enter the OTP: ").strip()
        if entered == otp:
            return True            # caller discards the OTP => works only once
        left = MAX_OTP_TRIES - attempt
        if left:
            print(f"Wrong OTP. {left} attempt(s) left.")
    print("Too many wrong attempts. OTP is now invalid.")
    return False


# ---------- main reset flow ----------
def forgot_password():
    print("\n--- FORGOT PASSWORD ---")
    customers = load_customers()

    mobile = input("Enter your registered mobile number: ").strip()
    if not valid_mobile(mobile):
        print("Invalid mobile number. Enter 10 digits starting with 6-9.")
        return
    if mobile not in customers:
        print("This mobile number is not registered with the pharmacy.")
        return

    name, old_hash = customers[mobile]
    otp = generate_otp()
    print(f"\nHello {name}! Your OTP is: {otp}   (demo: shown on screen)\n")

    if not verify_otp(otp):
        return
    otp = None                      # OTP used once - cannot be reused
    print("OTP verified.\n")

    while True:
        new_password = input("Enter new password (min 8 chars, with a digit): ")
        problem = password_problem(new_password, old_hash)
        if problem:
            print("Rejected:", problem)
            continue
        if input("Confirm new password: ") != new_password:
            print("Passwords do not match. Try again.")
            continue
        break

    customers[mobile][1] = hash_password(new_password)
    save_customers(customers)
    print("\nPassword reset successful! You can now log in.")


def login():
    print("\n--- LOGIN ---")
    customers = load_customers()
    mobile = input("Mobile number: ").strip()
    password = input("Password: ")
    if mobile in customers and customers[mobile][1] == hash_password(password):
        print(f"Welcome, {customers[mobile][0]}!")
    else:
        print("Invalid mobile number or password.")
        print("Tip: choose option 2 if you forgot your password.")
