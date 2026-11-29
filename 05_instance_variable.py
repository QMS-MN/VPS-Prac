class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


student1 = Student("Mohan", 80)
student2 = Student("Akash", 90)

student1.marks = 85

print(student1.name, student1.marks)
print(student2.name, student2.marks)
