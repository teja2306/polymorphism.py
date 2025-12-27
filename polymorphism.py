class Messenger:
    def send_message(self):
        print("i am sending message")
    def receive_message(self):
        print("i am receiving message")   
class Fmessenger(Messenger):
    def send_message(self):
        print("i am sending message from facebook")
    def receive_message(self):
        print("i am receiving message from facebook") 
class Wmessenger(Messenger):
   def send_message(self):
        print("i am sending message from whatsapp")
   def receive_message(self):
        print("i am receiving message from whatsapp") 
   def live_location(self):
        print("i am sending live location")

class Imessenger(Messenger):
    def send_message(self):
        print("i am sending message from instagram")
    def receive_message(self):
        print("i am receiving message from instagram") 
def display(ref):
    ref.send_message()
    ref.receive_message()
    if ref==W:
        ref.live_location()
F=Fmessenger()
W=Wmessenger()
I=Imessenger()

display(F)
display(W)
display(I)