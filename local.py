class employee:
    def __init__(self):
        salary=1000
        print("inside variable",salary)
        print("***END***")
    print("outside init not accessible")
print("ouside init not accessible")
e1=employee()