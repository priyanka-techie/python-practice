students={
  "Priyanka":[90,91,93],
  "Priya":[85,90,88]
  }
for name,marks in students.items():
  print(name,"=>",sum(marks) / len(marks))