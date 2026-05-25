class InsufficientBalanceException(Exception):
    pass
class Bank:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
        self.amount=amount
        if amount>=self.balance:
            
            raise InsufficientBalanceException("insufficient balance")

            
        else:
            self.balance-=amount
            print("withdrawal successful",amount)
            print("remaining balance",self.balance)
balance=int(input("enter the balance : "))
amount=int(input("enter the amount to withdraw : "))
b=Bank(balance)
try:
    b.withdraw(amount)
except InsufficientBalanceException as e:
    print(e)
     
     