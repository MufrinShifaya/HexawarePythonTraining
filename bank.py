class Bank:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self):
        self.balance += 500

    def withdraw(self):
        self.balance -= 200

    def check_balance(self):
        print(self.balance)

    def add_interest(self):
        self.balance += self.balance * 0.05

    def display(self):
        print("Balance:", self.balance)


b = Bank(1000)
b.deposit()
b.withdraw()
b.add_interest()
b.check_balance()
b.display()