import pandas as pd

df = pd.DataFrame({"Marks": [50, 60, 90]})
df["Bonus"] = df["Marks"].apply(lambda x: x + 5)
print(df)
