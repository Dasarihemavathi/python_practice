class parent:
    
    def __init__(self):
        print("iam a A's init")
        
    def show(self):
        print("iam in A class")
class child(parent):
    def display(self):
        super().show()
        super().__init__()
        

c=child()

c.display()