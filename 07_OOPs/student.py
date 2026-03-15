
class Student:

    # class variables
    max_marks =100
    total_students = 0

    def __init__(self, name, age, branch, marks):
        #instance variables
        self.name =name
        self.age = age
        self.branch = branch
        self.marks = marks
        Student.total_students +=1

    def describe(self):
        print(f" {self.name} from {self.branch} attained {self.marks}/{Student.max_marks}")


ravi = Student("Ravi", 24, "MPC", 45)
kumar = Student("Kumar", 24, "BiPC", 99)

ravi.describe()
kumar.describe()

print(f"Total Students: {Student.total_students}")