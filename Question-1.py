# Python OOP: Abstract Class & Method Example

from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length=10, breadth=5):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        print("Area of Rectangle:", self.length * self.breadth)

class Circle(Shape):
    def __init__(self, radius=7):
        self.radius = radius

    def calculate_area(self):
        print("Area of Circle:", round(math.pi * self.radius ** 2, 2))

rect = Rectangle()
circ = Circle()

rect.calculate_area()
circ.calculate_area()
