import os, pandas as pd, seaborn as sns, matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "data.csv"))

sns.countplot(x="Department", data=df)
plt.title("Employee Count by Department")
plt.show()
