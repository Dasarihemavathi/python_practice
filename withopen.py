class readFile:
    def readcontent(self):
        
        With open("learn.txt","r") as file:
            
        print(file.read())
        
r=readFile()
r.readcontent()
