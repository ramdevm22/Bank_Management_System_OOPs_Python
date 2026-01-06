from account import Account

class Bank:
    def __init__(self):
        self.accounts = {}
        self.next_account_number = 1001

    def create_account(self, name, initial_deposit):
        account = Account(self.next_account_number, name, initial_deposit)
        self.accounts[self.next_account_number] = account
        print(f"Account created successfully! Account Number: {self.next_account_number}")
        self.next_account_number += 1

    def deposit(self, acc_no, amount):
        if acc_no in self.accounts:
            self.accounts[acc_no].deposit(amount)
        else:
            print("Account not found!")

    def withdraw(self, acc_no, amount):
        if acc_no in self.accounts:
            self.accounts[acc_no].withdraw(amount)
        else:
            print("Account not found!")

    def check_balance(self, acc_no):
        if acc_no in self.accounts:
            print(f"Current Balance: {self.accounts[acc_no].balance}")
        else:
            print("Account not found!")

    def show_account(self, acc_no):
        if acc_no in self.accounts:
            self.accounts[acc_no].display()
        else:
            print("Account not found!")