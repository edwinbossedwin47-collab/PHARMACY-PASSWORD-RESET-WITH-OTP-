"""main.py - menu for the Pharmacy Password Reset project."""
from reset import login, forgot_password


def main():
    while True:
        print("\n===== PHARMACY CUSTOMER PORTAL =====")
        print("1. Login")
        print("2. Forgot password?")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            login()
        elif choice == "2":
            forgot_password()
        elif choice == "3":
            print("Thank you for visiting the pharmacy. Stay healthy!")
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")


main()
