class Father:
    def drive(self):
        print("knows how to drive")
    
class Mother:
    def cook(self):
        print("knows hoe to cook")

class Son (Father,Mother):
    def play(self):
        print("son knows how to play")

s=Son()
s.play()
s.drive()
s.cook()