class Student:
  def __init__(self,name,marks):
     self.name = name
     self.marks = marks
  def get_average(self):
     return sum(self.marks) / len(self.marks)
s1=Student("Priyanka", [90,85,88])
print("Name:",s1.name)
print("Average Marks:",s1.get_average())
  