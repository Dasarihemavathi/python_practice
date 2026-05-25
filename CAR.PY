class Car:
    def __init__(self):
        self.model=2026
    def assignBrand(self):
        self.brand="toyota"
class windsor(Car):
    def __init__(self):
        self.enginecountry="British"
w=windsor()
print(w)
print("Before",w.__dict__)
w.assignBrand()
print("After",w.__dict__)

