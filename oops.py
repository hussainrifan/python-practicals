# class BankAccount:

#     def __init__(self):
#         self.__balance = 1000

#     # def get_balance(self):
#     #     return self.balance

# account = BankAccount()

# print(account.__balance)

# class BankAccount2:

#     def __init__(self):
#         self.__balance = 1000

#     def get_balance(self):
#         return self.__balance

# account = BankAccount2()

# print(account.get_balance())

from abc import ABC, abstractmethod

class Account(ABC):

    @abstractmethod
    def withdraw(self):
        pass

    @abstractmethod
    def deposite(self):
      print("deposited")
    
    

# class SavingsAccount(Account):

#     def withdraw(self):
#         print("Amount Withdrawn")
#     def deposite(self):
#       print("deposited")

# acc = SavingsAccount()
# acc.withdraw()
# acc.deposite()


# class currentaccount(Account):
#    def withdraw(self):
#         print("Amount Withdrawn")
#    def deposite(self):
#       print("deposited")
     

# acc = currentaccount()
# acc.withdraw()
# acc.deposite()





# def decorater(function):
#   def wrapper():
#     print("hello")
#     function()

#   return wrapper()
    
# @decorater
# def mydecorater(): 
#   print("decoraters")
num=[1,2,3,4,5]

def decorater(function):
  def wrapper(num):
    temp=[]
    for i in num:
      temp.append(i*2)
      
    function(temp)

  return wrapper 



@decorater
def number(num):
  print(num)

number(num)
num2=[6,7,8,9,0]
@decorater
def number2(num2):
  print(num2)

number2(num2)
  