class Account:
    def __init__(self, name, password, balance=0):
        self.name = name
        self.password = password
        self.balance = balance

    def deposit(self, amount, password):
        if password != self.password:
            return [False, "Password is incorrect!\n"]
        if amount <= 0:
            return [False, "Invalid deposit amount!\n"]

        self.balance += amount
        return [True, f"Amount Deposited Successfully. Current Balance is: {self.balance}\n"]

    def withdraw(self, amount, password):
        if password != self.password:
            return [False, "Password is incorrect!\n"]
        if amount <= 0:
            return [False, "Invalid Amount!\n"]
        if self.balance < amount:
            return [False, "Insufficient Balance!\n"]

        self.balance -= amount
        return [True, f"Amount withdrawn Successfully. Current Balance is: {self.balance}\n"]

    def show(self):
        print(f"Name: {self.name}")
        print(f"Balance: {self.balance}")
        print(f"Password: {self.password}\n")
