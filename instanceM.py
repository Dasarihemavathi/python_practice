class BookMyShow:
    def makepayment(self):
        print("payment is successfull")
b=BookMyShow()
print(b.__dict__)
print(b.__class__)
print(b.__class__.__dict__)
print(b.__class__.__dict__['makepayment'])
b.makepayment()
    