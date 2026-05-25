class ATM:
    def __init__(self):
        self.__balance=1000
    def getbalance(self):
        return self.__balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print("deposit successful",amount)
            print("current balance",self.getbalance())
        else:
            print("invalid transaction")
    def withdrawl(self):
        amount=int(input("enter the amount to withdrawl : "))
        if amount>=0 and amount<=self.__balance:
            self.__balance-=amount
            print("withdrawl successful",amount)
            print("current balance",self.getbalance())
        else:
            print("invalid transaction")
c=ATM()
c.getbalance()
c.deposit(9007090)

