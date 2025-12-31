import os, pandas as pd, seaborn as sns, matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "data.csv"))

sns.barplot(x="Department", y="Salary", data=df)
plt.title("Average Salary by Department")
plt.show()
