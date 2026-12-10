class BankAccount:
    def __init__(self, name, balance):
        self.name=name
        self.balance=balance

    def display(self):
        self.name
        self.balance

cus= BankAccount("YES", 1000)
cus.display()
print(f"Your name: {cus.name} and balance you have is {cus.balance}")