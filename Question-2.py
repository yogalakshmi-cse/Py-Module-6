# Python OOP: Encapsulation with Private Members

class Rectangle:
    def __init__(self):
        self.__length = 12
        self.__breadth = 8
        print("Length:", self.__length)
        print("Breadth:", self.__breadth)

rect = Rectangle()
