class readFile:
    def readcontent(self):
        file=open("learn.txt","a")
        file.write("this is appended a content")
       
        file.close()
        print("content is appended successfully")
        
r=readFile()
r.readcontent()