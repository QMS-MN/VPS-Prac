class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        print(self.name, "scored", self.marks)


student1 = Student("Mohan", 85)
student2 = Student("Akash", 92)

student1.result()
student2.result()
