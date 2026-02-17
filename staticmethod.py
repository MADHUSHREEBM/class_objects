class Student:
    college_name = "ABC College"

    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("College:", Student.college_name)

    # Classmethod to change college name
    @classmethod
    def change_college(cls, new_name):
        cls.college_name = new_name

    # Staticmethod to check pass/fail
    @staticmethod
    def is_pass(marks):
        if marks >= 35:
            return "Pass"
        else:
            return "Fail"


# Main Program
s1 = Student("Madhu", 101)
s2 = Student("Anu", 102)

# Before changing college
s1.display()
s2.display()

# Change college name
Student.change_college("XYZ Engineering College")

# After changing college
s1.display()
s2.display()

# Check pass/fail
print(Student.is_pass(40))   # Pass
print(Student.is_pass(20))   # Fail
