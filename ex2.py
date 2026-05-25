class employee:
    cname='DCL' #class variable
    def __init__(self):
        self.id=None#first method to create instance varaible
        self.name=None
print("invoked from class object space",employee.cname)
e1=employee()
print("invoked from class object space",e1.cname)
e1.cname="google"#we cannot modify class variable using object reference
print("invoked from object",e1.cname)
employee.cname="meta"
print(employee.cname)
e1.salary=1000;#second method to create instance variable using object reference
print(e1.salary)
print(e1)

