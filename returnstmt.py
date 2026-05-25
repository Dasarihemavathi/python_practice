class SkyScanner:
    def searchFlights(self,source,destination):
        noOfFlights=1
        namOfAirlines="indigo"
        return "no of flights is",noOfFlights,"and name of airlines is ",namOfAirlines
s=SkyScanner()#option 1 of capturing data from return
flightinfo=s.searchFlights("bangalore","bangkok")
print(flightinfo)
#option 2 of capturing data from return 
print(s.searchFlights("hyderabad","bangalore"))

