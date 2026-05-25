# class Test:
#     pass
# t=Test()
# t.name="hemavathi"
# print(t)
# print(t.name)
# print(t.__dict__)

class BankAccount:
    def __init__(self,name,age,adharno,no,dob):
        self.name=name
        self.age=age
        self.adharno=adharno
        self.no=no
        self.dob=dob    
    def createAccount(self):
        print("account creted successfully")
b=BankAccount("hemavathi",22,1234567890,9876543210,"01-01-2000")
b.createAccount()
print("****one way to print the variables****")
print("user name is",b.name)
print("user age is",b.age)
print("user adharno is",b.adharno)  
print("user no is",b.no)
print("user dob is",b.dob)
print("******another way to print the variables******")
print(b.__dict__)
