from abc import ABC, abstractmethod

class AC(ABC):
    @abstractmethod
    def m1(self):
        pass


class A(AC):
    def m1(self):
        print("Actual implementation")


class NullObjectOfAC(AC):
    def m1(self):
        print('Null Case')
        # pass


class Client:
    def __init__(self, obj=None):
        self.obj = obj if obj is not None else NullObjectOfAC()

    def execute(self):
        self.obj.m1()


# Actual object
client1 = Client(A())
client1.execute()  # Actual implementation

# No object provided
client2 = Client()
client2.execute()  # Nothing happens