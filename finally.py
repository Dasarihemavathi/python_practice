class Test:
    def divide(self,a,b):
        try:
            result=a/b
            print(result)
        except ZeroDivisionError:
            print("error: denominator should not be zero")
        except TypeError:
            print("error:both numbers should be numbers")
        except Exception as e:
            print("unexpected error occured :",str(e))
        finally:
            print("excution of divide method is completed")
t=Test()
t.divide(10,80)
