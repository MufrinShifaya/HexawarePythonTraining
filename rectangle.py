class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        print(self.length * self.breadth)

    def perimeter(self):
        print(2 * (self.length + self.breadth))

    def square_area(self):
        print(self.length ** 2)

    def double_length(self):
        print(self.length * 2)

    def display(self):
        print(self.length, self.breadth)


r = Rectangle(10, 5)
r.area()
r.perimeter()
r.square_area()
r.double_length()
r.display()