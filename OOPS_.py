# To get access of private data
# class Student:
#     def __init__(self,marks):
#         self.__marks = marks
#     def get_marks(self):
#         return self.__marks
    
        
# s1 = Student(100)
# print(s1.get_marks())

# class Bankaccount:
#     def __init__(self,balance):
#         self.__balance = balance
#     def get_balance(self):
#         return self.__balance
# s1 = Bankaccount(1000000000)
# print(s1.get_balance())
        
# class Student:
#     def __init__(self,marks):
#         self.__marks = marks
#     def get_marks(self):
#         return self.__marks
#     def set_marks(self,new_marks):
#         self.__marks = new_marks
        
    
        
# s1 = Student(100)
# s1.set_marks(80)
# print(s1.get_marks())
        

#QUESTION
class Account():
    def __init__(self,balance):
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
        else:
            print("Insufficient balance")
    def deposit(self,amount):
        self.__balance = amount
s1 = Account(10000)
s1.deposit(500)
print(s1.get_balance())
#ABSTRACTION--------------------------------------------------------------------------
# class Payment:
#     def pay(self,amount):
#         pass
# class UPI(Payment):
#     def pay(self, amount):
#         print("paid using upi:",amount)
# class Card(Payment):
#     def pay(self, amount):
#         print("paid using card:",amount)
# class Cash(Payment):
#     def pay(self, amount):
#         print("paid using cash:",amount)
        
        
# obj = UPI()
# obj = Card()
# obj.pay(12)
