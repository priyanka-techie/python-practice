class Student:
    school = "ABC School"

    def __init__(self, name):
        self.name = name

    @classmethod
    def get_school(cls):
        return cls.school

    @staticmethod
    def welcome():
        return "Welcome to the school!"

s = Student("Priyanka")
print(Student.get_school())
print(Student.welcome())
