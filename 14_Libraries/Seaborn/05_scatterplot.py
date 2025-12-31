import os, pandas as pd, seaborn as sns, matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "data.csv"))

sns.scatterplot(x="Experience", y="Salary", hue="Department", data=df)
plt.title("Salary vs Experience")
plt.show()
