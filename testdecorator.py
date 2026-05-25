class Test:
    
    def verifyuser(func_name):
        def wrapper_name(self):
            print("verifying user....")
            func_name(self)
            print("user has completed the operation, logged out succesfuly")
        return wrapper_name
    
    @verifyuser
    def starttest(self):
        print("student started the test")
    @verifyuser
    def applyforhallticket(self):
        print("student applied for hall ticket")
        
t=Test()

t.applyforhallticket()

t.starttest()






