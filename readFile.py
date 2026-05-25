class readFile:
    def readcontent(self):
        file=open("learn.txt","r")
        print(file.read())
        file.close()
r=readFile()
r.readcontent()