class A:
    def __init__(s):
        s.x = 1
        s._y = 2
        s.__z = 3
a = A()
print(a.x, a._y, a._A__z)