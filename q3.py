from abc import ABC, abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    
    @abstractmethod
    def recipt(self):
        pass
    
class Gpay(payment):
    def pay(self):
        print("payment through gpay")
     
    def recipt(self):
        print("gapay recipt")
class credit CreditCard(payment):
    def pay(self):
        print("payment via credit card")
        
    def recipt(self):
        print("recipt froim the credit card")
g=Gpay()
g.pay()
g.recipt()

c=CreditCard()
c.pay()
c.recipt()







    