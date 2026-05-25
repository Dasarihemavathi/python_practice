class bookmyshow:
    def __init__(self):
        self.moviename=None
        print(self)
    def assignmoviename(self):
        self.moviename="drndr"
        print(self)
print("***obj1***")
b=bookmyshow()
print(b)
print(b.moviename)
b.moviename="toxic"

print(b.moviename)
b.assignmoviename()
print(b.moviename)

print("***obj2***")
b1=bookmyshow()
print(b1)
print(b1.moviename)
b1.moviename="toxic"
print(b1.moviename)
b1.assignmoviename()
print(b1.moviename)
