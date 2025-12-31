import matplotlib.pyplot as plt
subjects = ["Maths","Science","English"]
marks = [85,90,78]
plt.bar(subjects,marks)
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Student Marks")
plt.show()