#Inheritance-----------------------------------------
# class Human:
#     def eat(self):
#         print("human can eat")
# class Student(Human):
#     def study(self):
#         print("student can study")
# s1 = Student()
# s1.eat()


# class Animal:
#     def sound(self):
#         print("All animal can speak")
# class Dog(Animal):
#     def pet(self):
#         print(" only Dog can bark")
# s1 = Dog()
# s1.sound()

# class Nokia:
#     def old_phone(self):
#         print("Only calling can be performed!!")
# class Smartphone(Nokia):
#     def new_phone(self):
#         print("Can performing eveything!!")
# s1 = Smartphone()
# s1.old_phone()

# class Parent:
#     def __init__(self):
#         print("this is a parent constructor")
# class Child(Parent):
#     def __init__(self):
#         super().__init__()
#     print("this is a child constructor")
    
# obj = Child()

#METHOD OVERRIDING-------------------------------------------
# class Parent:
#     def work(self):
#         print("I will go to work")
# class Child(Parent):
#     def work(self):
#         print("I will go tho school")
        
# obj = Child()
# obj.work()
            
#   MULTIPLE INHERITANCE-----------------------------------------------           
# class Teacher:
#     def teaching(self):
#         print("Teacher is teaching")
# class Coder:
#     def coding(self):
#         print("COder is coding")
# class Student(Teacher,Coder):
#     pass
# obj = Student()
# obj.coding()
# obj.teaching()


# class Parent:
#     def __init__(self):
#         self._x = 100
# class Child(Parent):
#     def show(self):
#         print(self._x)
        
# obj = Child()
# obj.show()


# question1----------------------------------------------------------
# class Person:
#     def __init__(self,name):
#         self.__name = name
#     def get_name(self):
#         return self.__name
# class Student(Person):
#     def show_name(self):
#         print(self.get_name())
# s1 = Student("Sam")
# s1.show_name()

#question2-------------------------------------------------------------
# class Account:
#     def __init__(self,balance):
#         self._balance = balance
#     def show_balance(self):
#         print(self._balance)
# class Saving(Account):
#     def add_money(self,amount):
#         self._balance += amount
#         print("Money Added:", amount)
#         print("Updated Balance:",self._balance)
# obj = Saving(50000)
# obj.show_balance()

# obj.add_money(500)
# obj.show_balance()
        
#DIAMOND PROBLEM--------------------------------------------------------------
# class A:
#     print("a")                                              
# class B(A):
#     print("b")
# class C(A):
#     print("c")
# class D(B,C):
#     print("d")
       
# obj = D()

#POLYMORPHISM

# class Dog:
#     def speak(self):
#         print("bark")
# class Cat:
#     def speak(self):
#         print("meow")
# obj = Cat()
# obj1 = Dog()
# obj.speak()
# obj1.speak()


# class Human:
#     def speak(self):
#         print("human is speaking")
# class Baby:
#     def speak(self):
#         print("baby is crying")
# class Dog:
#     def speak(self):
#         print("dog is barking")
# #polymorphism in action
# h = Human()
# b= Baby()
# d = Dog()

# h.speak()
# b.speak()
# d.speak()

a=10
b=a
b=20
print(a)
print(b)