class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def check_balance(self):
        print(f"Your balance is: ₹{self.balance}")

    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be positive.")
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        except ValueError as e:
            print("Error:", e)

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive.")
            if amount > self.balance:
                raise ValueError("Insufficient funds.")
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        except ValueError as e:
            print("Error:", e)


# --- Demo ---
atm = ATM(1000)

while True:
    print("\n--- ATM Menu ---")
    print("press 1. Check Balance 2. Deposit 3. Withdraw 4. Exit")
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            atm.check_balance()
        elif choice == 2:
            amt = float(input("Enter deposit amount: "))
            atm.deposit(amt)
        elif choice == 3:
            amt = float(input("Enter withdrawal amount: "))
            atm.withdraw(amt)
        elif choice == 4:
            print("Thank you for using the ATM!")
            break
        else:
            print("Invalid choice. Please try again.")
    except ValueError:
        print("Error: Please enter a valid number.")
