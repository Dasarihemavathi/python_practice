class bookmyshow:
    def makepayment(self,paymenttype):
        print(paymenttype,"payment is successfull")
        
    def makepayment1(self,paymenttype,username):
        self.type=paymenttype
        self.name=username
        print(self.type,"payment is successfull")
        print(self.name,"is user")
        
b=bookmyshow()
b.makepayment("UPI")
b.makepayment("credit card")
b.makepayment("cash")
b.type="internet banking"
print(b.type)
print(b.__dict__)