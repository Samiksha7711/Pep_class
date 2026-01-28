# # # # class Student:    ---------class
# # #     print("hey this is my first class")
# # # # s1 = Student() -----------object
# # # print(s1)

# # class Student:
# #     def __init__(self):
# #         self.name = "Sam"
# #                                      ----------default constructor
# # s1 = Student()
# # print(s1.name)


# class Student:
#     def __init__(self,Fullname):
#         self.name = Fullname               ----------parametrized constructor
        
# s1 = Student("Raunak")
# print(s1.name)


# class Student:
#     def __init__(self,Fullname ,marks):
#         self.Fullname = Fullname 
#         self.marks = marks
# s1 = Student("Sam",100)                            ------marks,fullname=attributes hai
# print(s1.Fullname, s1.marks)
        
# class Car:
#     name = "Karana"        ----------------phle constructor ko priority milega
#     def __init__(self,model_number ,colour):
#         self.model_number = model_number
#         self.colour = colour
# s1 = Car("Audi","black")
# print(s1.model_number,s1.colour)
        
# class Company:
#     Company_name = "TCS"                     ------class Attribute
#     def __init__(self,empolyee_name ,salary):
#         self.emolyee_name = empolyee_name
#         self.salary = salary

# s1 = Company("Karan",100000)
# s2 = Company("Arjun",50000)
# print(s1.Company_name)
# print(s1.emolyee_name,s1.salary)
# print(s2.emolyee_name,s2.salary)    

# class Car:
#     Showroom_name = "asd"
#     def __init__(self,model_name,car_price):
#         self.model_name = model_name
#         self.car_price = car_price
# s1 = Car("Audi",3000000)
# print(s1.Showroom_name)
# print(s1.model_name,s1.car_price)
                 

# class College:
#     college_name = "LPU"
#     def __init__(self,student_name,marks):
#         self.student_name = student_name
#         self.marks = marks
# s1 = College("Samiksha",100)
# s2 = College("Raunak",100)
# print(s1.college_name)
# print(s1.student_name,s1.marks)
# print(s2.student_name,s2.marks)             --------class attribute change krna

# College.college_name = "IIT"
# print(s1.college_name)
# print(s2.college_name)
# s1.student_name = "Anisha" --------------------object attribute change krna

# s2.marks = 50

# print(s1.student_name,s2.marks)    


# QUESTION

# class Student:
#     total_students = 0   # class attribute

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.total_students += 1   # increase count when object is created

# # creating objects
# s1 = Student("Samiksha", 21)
# s2 = Student("Riya", 20)
# s3 = Student("Raunak", 22)

# print("Total Students:", Student.total_students)
