class Animal:
    zoo="city zoo"
    def __init__(self):
        self.species="mammals"
    def sleep(self):
        print("animal is sleeping")
    @classmethod
    def eat(cls):
        print("animal is eating")
    @staticmethod
    def dance():
        print("animal is dancing")
class Dog(Animal):
    def bark():
        print("dog is barking")
dog1=Dog()
print(dog1.species)
dog1.sleep()
Dog.bark()
print(Dog.zoo)
Dog.eat()
Dog.dance()