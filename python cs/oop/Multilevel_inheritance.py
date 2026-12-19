class A:
    def a(self): print("a")
class B(A): pass
class C(B): pass
C().a()