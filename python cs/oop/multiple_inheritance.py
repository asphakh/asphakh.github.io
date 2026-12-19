class A:
    def f(s): print("A")
class B(A): pass
class C(A):
    def f(s): print("C")
class D(B, C): pass
D().f()
print([k.__name__ for k in D.__mro__])