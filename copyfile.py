class readFile:
    def readcontent(self):
        file1=open("learn.txt","r")
        data=file1.read()
        file1.close()
        
        file2=open("original.txt","w")
        file2.write(data)
        file2.close()
        print(file2)
        
        print("copied successfully")
        
        
       
r=readFile()
r.readcontent()
