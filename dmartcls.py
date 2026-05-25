class DMART:
    
    discountoneachproduct=0.10
    def __init__(self):
        self.gstn=None
        self.location=None
        
    def calculateprice(self,prodname,originalpriceofproduct):
        actualprice=originalpriceofproduct-(originalpriceofproduct*DMART.discountoneachproduct)
        print("actual price of",prodname,"after discount:",actualprice)
        
    @classmethod
    def reviseddiscountsale(cls,newdiscount):
        cls.discountoneachproduct=newdiscount
    @staticmethod
    def friskthecustomer():
        print("The customers are checked and validated")
print("*****static methods are called*****")
DMART.friskthecustomer()
        
print("*******PRICE WITH DEFAULT DISCOUNT**********")
d1=DMART()
d1.gstn=12345678;
d1.location="BTM"
d1.calculateprice("prestiege cooker",5000)
d2=DMART()
d2.gstn=65788949
d2.location="hyderabad"
d2.calculateprice("philips airfryer",8000)
DMART.reviseddiscountsale(0.20)
print("*****PRICE WITH REVISESD DISCOUNT DUE TO FESTIVAL********")
d1.calculateprice("prestiege cooker",5000)
d2.calculateprice("philips airfryer",8000)

