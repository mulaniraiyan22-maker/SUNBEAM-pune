#Q7.Create a class BankAccount with:
#account number balance
#Add methods to deposit and withdraw money.

class BankAccount:
    def __init__(self, acc_number, balance):
        self._acc_number = acc_number
        self._balance = balance

    def print_details(self):
        print(f"Account Number is: {self._acc_number}")
        print(f"Balance is : {self._balance}")

    def deposit(self, amount):
        if amount > 0:
            print("Amount can be Deposited")
            self._balance = self._balance + amount
            print(f"Deposited Amount:{amount}")
            print(f"Total Amount:{self._balance}")
        else:
            print("Amount can not be Deposited")

    def withdrawl(self, amount):
        if amount <= 0:
            print("Amount can not be Withdrawn")
        elif amount <= self._balance:
            print("Amount can be Withdrawn")
            self._balance = self._balance - amount
            print(f"Withdrawl Amount:{amount}")
            print(f"Total Amount:{self._balance}")
        else:
            print("Amount can not be Withdrawn (Insufficient Balance)")


c1 = BankAccount("ABC", 5000)
c1.print_details()
c1.deposit(500)
c1.withdrawl(1000)

