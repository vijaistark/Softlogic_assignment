from abc import ABC,abstractmethod
class animal:
    def sound(self):
        print("animal makes sound")
        
class dog (animal):
    def sound(self):
        print("dog barks")
        
        
a = dog()
a.sound()

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class UPI(Payment):
    def pay(self):
        print("Payment through UPI")

class Card(Payment):
    def pay(self):
        print("Payment through Card")

u1 = UPI()
c2 = Card()

u1.pay()
c2.pay()