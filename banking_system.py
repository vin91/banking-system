customers = [
    {
        "name": "Colin",
        "pin": 4895,
        "balance": 1000
    },
    {
        "name": "Cat",
        "pin": 9724,
        "balance": 5000
    },
    {
        "name": "Nadia",
        "pin": 6782,
        "balance": 50
    }
    # Replace with your details
    {"name": "vinaya", "pin": "1234", "balance": 6000.00}
]

print("================================")
print(" Welcome to Python Bank ")
print("================================")

current_customer = None
# Login loop
while current_customer is None:
    entered_pin = input("Please enter your PIN: ")

    for customer in customers:
        if customer["pin"] == entered_pin:
            current_customer = customer
            break

    if current_customer is None:
        print("Incorrect PIN. Please try again.\n")

print(f"\nHello {current_customer['name']}!")

# Main menu
while True:
    print("\n----- Main Menu -----")
    print("1. Check Balance")
    print("2. Make Withdrawal")
    print("3. Contact Customer Service")
    print("4. Change PIN")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        print(f"Your balance is £{current_customer['balance']:.2f}")

    elif choice == "2":
        try:
            amount = float(input("How much would you like to withdraw? £"))

            if amount <= 0:
                print("Please enter a valid amount.")

            elif amount > current_customer["balance"]:
                print("Insufficient funds.")

            else:
                current_customer["balance"] -= amount
                print(f"Withdrawal successful.")
                print(f"New balance: £{current_customer['balance']:.2f}")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "3":
        print("Customer Service")
        print("Phone: 0800 123 4567")
        print("Email: support@pythonbank.co.uk")

    elif choice == "4":
        new_pin = input("Enter a new 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            current_customer["pin"] = new_pin
            print("PIN changed successfully.")
        else:
            print("Error: PIN must be exactly 4 digits.")

    elif choice == "5":
        print("Thank you for using Python Bank. Goodbye!")
        break

    else:
        print("Invalid option. Please choose between 1 and 5.")


        