class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        print(self.a + self.b)

    def sub(self):
        print(self.a - self.b)

    def mul(self):
        print(self.a * self.b)

    def div(self):
        print(self.a / self.b)

    def square(self):
        print(self.a ** 2)


c = Calculator(10, 5)
c.add()
c.sub()
c.mul()
c.div()
c.square()