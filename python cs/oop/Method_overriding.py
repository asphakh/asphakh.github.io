class A:
    def show(self): print("Parent")
class B(A):
    def show(self): print("Child")
B().show()