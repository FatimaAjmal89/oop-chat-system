
class User:

    def __init__(self,username):
        self.username = username

class Messages:

    def __init__(self,user_obj: User,text):
        self.sender= user_obj
        self.text = text

    def __str__(self):
        return f"{self.sender.username} : {self.text}"

class ChatRoom:
    def __init__(self,roomname):
        self.roomname = roomname
        self.messages = []

    def sending(self,user_obj : User,textt):

        m1 = Messages(user_obj,textt)

        self.messages.append(m1)



    def chathistory(self):
        for msg in self.messages:
            print(msg)

u1 = User("fata")
c1 = ChatRoom("uss")
c1.sending(u1,"hiiii")


u2 = User("H")
c1.sending(u2,"hqhqhq")

c1.chathistory()



