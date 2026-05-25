class Father:
    def drive(self):
        print(" father  knows how to drive")
    
class Mother:
    def drive(self):
        print("mother son knows how to drive")
    def cook(self):
        print("mother knows how to cook")

class Son (Father,Mother):
    def play(self):
        print("son knows how to play")

class Daughter(Mother,Father):
    def read(self):
        print("daughter knows how to read")
        
print("****son prperties****")
s=Son()
s.play()
s.drive()
s.cook()
print("*****daughter properties*****")
d=Daughter()
d.read()
d.drive()
d.cook()
