import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Year": [2021, 2022, 2023],
    "Sales": [200, 300, 450]
}

df = pd.DataFrame(data)

df.plot(x="Year", y="Sales", kind="bar")
plt.title("Yearly Sales")
plt.show()
