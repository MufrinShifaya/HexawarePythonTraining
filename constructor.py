class Student:

    # Constructor
    def __init__(self, name, department, mark1, mark2, mark3):
        self.name = name
        self.department = department
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3

    # Method 1
    def display_details(self):
        print("Name:", self.name)
        print("Department:", self.department)

    # Method 2
    def calculate_total(self):
        total = self.mark1 + self.mark2 + self.mark3
        print("Total Marks:", total)
        return total

    # Method 3
    def calculate_average(self):
        total = self.calculate_total()
        average = total / 3
        print("Average:", average)
        return average

    # Method 4
    def check_result(self):
        average = self.calculate_average()

        if average >= 50:
            print("Result: Pass")
        else:
            print("Result: Fail")

    # Method 5
    def display_grade(self):
        average = self.calculate_average()

        if average >= 90:
            print("Grade: A")
        elif average >= 75:
            print("Grade: B")
        elif average >= 50:
            print("Grade: C")
        else:
            print("Grade: Fail")


# Creating object
student = Student("Mufrin", "CSE", 85, 90, 80)

# Calling methods
student.display_details()
student.calculate_total()
student.calculate_average()
student.check_result()
student.display_grade()