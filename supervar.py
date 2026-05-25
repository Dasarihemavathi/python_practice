class parent:
    x=10
    
    def __init__(self):
        self.y=20
        print("iam a A's init")
        
    def show(self):
        print("iam in A class")
class child(parent):
    def display(self):
        super().show()
        super().__init__()
        #print(super().x)
        print(self.y)
        

c=child()

c.display()
