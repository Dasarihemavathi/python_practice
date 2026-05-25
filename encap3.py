class Student:
    def __init__(self):
        self.id = 101
        self.__marks = 100   # ✔️ initialize private variable

    def getstumarks(self):
        return self.__marks

    def setstumarks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated successfully, current marks:", self.getstumarks())
        else:
            print("Invalid marks")


class Teacher:
    # pass by reference
    def modifyMarks(self, studentObject, marks):
        studentObject.setstumarks(marks)


# Objects
s = Student()
t = Teacher()

print("Initial marks:", s.getstumarks())

marks = int(input("Enter marks to update: "))
t.modifyMarks(s, marks)