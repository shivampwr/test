class BankAccount:
     def __init__(self):
          self.__balance = 10000

   
     def deposit(self):
          self.__balance += 10000

     def withdraw(self):      
          self.__balance -= 10000

     
     def get_balance(self):
        print(self.__balance)

a = BankAccount()
a.get_balance()
a.deposit()
a.withdraw ()       

a.get_balance()