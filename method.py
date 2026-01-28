# Instance Method
# class Student:
#     def __init__(self,name):
#         self.name = name
        
# def show(self):
#             print("My name is:",self.name)
# s1 = Student("SAMIKSHA")
# s1.show() 

# Class Method
# class Student:
#     total = 0
# @classmethod
# def show_total(cls):
#     print("Total:", cls.total)
    
#     Student.show_total()
       
# #Static method    
# class Math:
#     @staticmethod
#     def add(a, b):
#         return a + b
# print(Math.add(10, 20))
    
#   QUESTION: 
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def show(self):
#         print("YOUR NAME IS: ",self.name,self.marks)
# s1 = Student("samiksha" ,100)
# s1.show()

#question----
class Student:
    def __init__(self,name):
        self.name = name
    def show(self):
        print("my name is:",self.name)
    @staticmethod
    def college():
        print("LPU")
       
         
s1 = Student("samiksha")

s1.show()
s1.college()

        
        