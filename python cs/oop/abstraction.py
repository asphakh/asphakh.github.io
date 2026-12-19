from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass
class Sq(Shape):
    def __init__(s, a): s.a = a
    def area(s): return s.a ** 2
print(Sq(4).area())