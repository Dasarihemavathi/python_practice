#*args

class A:
    def display(self,*args):
        print(args)
    
a=A()
a.display(1,2,3,4,4,4,'hema','dasari',[1,2,3],(5,6,7))

#___________________**kwargs___________
class B:
    def display(self,**kwargs):
        print(kwargs)
b=B()
b.display(sid=533,sname='hema',smail='hema@gmail.com')
