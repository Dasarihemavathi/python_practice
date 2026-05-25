class readFile:
    def readcontent(self):
        file=open("learn.txt","a")
        
        file.append("how r u all")
        file.close()
        print("write is successful")
r=readFile()
r.readcontent()