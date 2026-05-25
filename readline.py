class readFile:
    def readcontent(self):
        file=open("learn.txt","r")
        print(file.readline())
        print(file.readline())

        
        file.close()
r=readFile()
r.readcontent()
