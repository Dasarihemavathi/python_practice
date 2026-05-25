class Animal:
    def eat(Self):
        print("all animals eat")

class Dog(Animal):
    def bark(self):
        print("dog barks")
        
class BabyDog(Dog):
    def weep(self):
        print("babydogs are weeping")

print("************babydogs properties*******")
b=BabyDog()
b.eat()
b.bark()
b.weep()

print("***********dog properties**************")
d=Dog()
d.eat()
d.bark()

print("************Babydogs properties********")
a=Animal()
a.eat()