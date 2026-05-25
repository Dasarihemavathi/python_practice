class employee:
    def __init__(self):
        self.id=None
        self.name=None
e1=employee()
e2=employee()
print("********** BEFORE VARIABLE DATA ASSIGN*******")
print(e1.id)
print(e1.name)
print(e2.id)
print(e2.name)
print("*********AFTER VARIABLE DATA ASSIGN*******")
e1.id=553
e1.name="hema"
e2.id=554
e2.name="renu"
print(e1.id)
print(e1.name)
print(e2.id)
print(e2.name)
