class Cat:
    def speak(s): print("Meow")
class Dog:
    def speak(s): print("Woof")
for x in (Cat(), Dog()): x.speak()