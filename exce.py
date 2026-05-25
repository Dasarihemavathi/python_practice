class calculate:
    def divide(self,b):
        try:
           
            print("iam in the outer try block")
            a=int(input("enter the value of a :"))
           
            try:
                c=a/b
                print(c)
            except ZeroDivisionError:
                print("denominator cannot be a zero")
                
        except ValueError:
            
            print("please enter only number value as an input")
c=calculate()
c.divide(10)
