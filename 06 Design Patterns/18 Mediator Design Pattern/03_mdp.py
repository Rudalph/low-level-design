class User:
    def __init__(self, mediator, name):
        self.mediator = mediator
        self.name = name
        self.mediator.all_users.append(self)
    
    def send_everyone(self, sender, message):
        self.mediator.send_everyone(sender, message)
        
    def send_private(self, sender, receiver, message):
        self.mediator.send_private(sender, receiver, message)
    
    def receive_message(self, sender, receiver, message):
        print(f'Received from {sender} to {receiver}: {message}')
        
        
class Mediator:
    def __init__(self):
        self.all_users = []
        
    def send_everyone(self, sender, message):
        for user in self.all_users:
            if user.name != sender:
                user.receive_message(sender, user.name, message)
                
    def send_private(self, sender, receiver, message):
        for user in self.all_users:
            if user.name == receiver:
                user.receive_message(sender, 'to You', message)

mediator = Mediator() 
           
user1 = User(mediator, 'Rudalph')
user2 = User(mediator, 'Shruti')
user3 = User(mediator, 'Varinder')


user1.send_everyone(user1.name,'Hello All')
user1.send_private(user1.name, user2.name,'Hello Shruti')