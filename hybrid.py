class A:
    def display(self):
        print("class A is displaying")
class B(A):
    def run(self):
        print("class B runs")
class C(A):
    def runner(self):
        print("class C is a runner")
class D(B,C):
    print("class D is inheriting the properties from class B and C")
print("class D properties")
d=D()
d.display()
d.run()
d.runner()
print("class C properties")
c=C()
c.runner()
c.display()
print("class B properties")
b=B()
b.run()
b.display()
print("class A properties")
a=A()
a.display()
