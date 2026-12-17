from abc import ABC, abstractmethod

class Shape(ABC):
    def area(self):
        pass

class rectangle(Shape):
    def area(self):
        self.width = 100
        self.height =300
        result = self.width*self.height
        return result
r = rectangle()

print(f"The area of rectangle is = {r.area()}")

