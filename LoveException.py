class loveException(Exception):
        def __init__(self, message):
            super().__init__(message)

class prabhu:
    def expresslove(self, girlFriendName):
        if girlFriendName == "hema":
            print("I love you hemaa ❤️")
        else:
            raise loveException("I am not interested now, get a job and then we will talk about love 😅")

p = prabhu()
girlFriendName = input("Enter the name of your girlfriend: ")

try:
    p.expresslove(girlFriendName)
except loveException as e:
    print(e)
    
    