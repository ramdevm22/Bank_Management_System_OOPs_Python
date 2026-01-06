from bank import Bank

def main():
    bank = Bank()

    while True:
        print("\n===== Bank Management System =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. View Account Details")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter name: ")
            initial = float(input("Enter initial deposit: "))
            bank.create_account(name, initial)

        elif choice == '2':
            acc = int(input("Enter account number: "))
            amt = float(input("Enter amount to deposit: "))
            bank.deposit(acc, amt)

        elif choice == '3':
            acc = int(input("Enter account number: "))
            amt = float(input("Enter amount to withdraw: "))
            bank.withdraw(acc, amt)

        elif choice == '4':
            acc = int(input("Enter account number: "))
            bank.check_balance(acc)

        elif choice == '5':
            acc = int(input("Enter account number: "))
            bank.show_account(acc)

        elif choice == '6':
            print("Thank you for using Bank Management System.")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()