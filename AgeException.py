class InvalidAgeException(Exception):
        pass

class checkAge:
    def validate(self,age):
        if age>=18:
            print("age is valid for voting")
        else:
            raise InvalidAgeException("age is not valid for voting")
c=checkAge()
try:
    c.validate(17)
except InvalidAgeException as e:
    print(f"invalid-age:",e)
    
    
    
    
    
    