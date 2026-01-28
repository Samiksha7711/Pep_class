class A:
    def message(self):
        print("this is message from class A")
class B(A):
    def message(self):
        print("this is message from class B")
class C(A):
    def message(self):
        print("this is message from class C")
class D(B,C):
    def message(self):
        print("this is message from class D")
        
obj = D()
obj.message()