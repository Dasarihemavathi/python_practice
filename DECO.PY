def log_deco(funt):
    def wrap(a,b):
        print("values",a, " " ,b)
        result=funt(a,b)
        print("result",result)
        return result
    return wrap    
def greater_first(funt):
    def wrap(a,b):
        if a<b:
            a,b=b,a
        return funt(a,b)
    return wrap
@log_deco
@greater_first
def divide(a,b):
    return a/b

@log_deco
@greater_first
def sub(a,b):
    return a-b
def add(a,b):
    return a+b
# sub=greater_first(sub)
# divide=greater_first(divide)
result=divide(2,4)
print(result)
result2=sub(10,90)
print(result2)
result3=add(5,9)
print(result3)


