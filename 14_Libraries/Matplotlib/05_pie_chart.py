import matplotlib.pyplot as plt
expenses = [40,25,20,15]
labels = ["Rent","Food","Travel","Others"]
plt.pie(expenses,labels=labels,autopct='%1.1f%%')
plt.title("Monthly Expenses")
plt.show()