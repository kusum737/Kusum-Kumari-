class BankAccount:
    def __init__(self):
    self.__balance=10000
def deposit(self,amount):
    self.__balance += amount:
    print(f"Depoisite{amount}. New amount:"{self.balance}")
def withdraw(self,amount):
        if amount>self.__balance:
            print("insufficeint")
            
        else:
            self.__balance -=amount
            print(f"withdraw{amount}. remain: {self.__balance}")
def get_balance(self):
    print(f"current balance: {self.__balance}")

obj1=BankAccount()
obj1.deposit(2000)
obj1.withdraw(5000)
obj1.get_balance()
          
          
          
obj2=BankAccount()
obj2.deposit(5000)
obj2.withdraw(1000)
obj2.get_balance()
          
          
          
          
          
              
    
    
    
    
    