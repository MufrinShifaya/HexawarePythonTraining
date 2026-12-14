class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name)

    def show_salary(self):
        print(self.salary)

    def bonus(self):
        print(self.salary * 0.10)

    def total_salary(self):
        print(self.salary * 1.10)

    def check_salary(self):
        print("High" if self.salary >= 30000 else "Low")


e = Employee("Arun", 40000)
e.display()
e.show_salary()
e.bonus()
e.total_salary()
e.check_salary()