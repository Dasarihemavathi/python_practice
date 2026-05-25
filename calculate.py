class Calculate:
    
    def add(self):#this is removed
        x=10
        y=20
        c=x+y
        print(c)
    def add(self,a,b):#this is removed
        return a+b

    def add(self,x,y):#this is picked
        a=x
        b=y
        c=a+b
        print(c)
obj=Calculate()
obj.add(10,30)
