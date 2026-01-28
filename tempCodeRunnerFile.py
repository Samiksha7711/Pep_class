
    
# obj = Child()

#METHOD OVERRIDING-------------------------------------------
class Parent:
    def work(self):
        print("I will go to work")
class Child(Parent):
    def work(self):
        print("I will go tho school")
        
obj = Child()