import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Marks": [70, 90, 80]
})

print(df.sort_values(by="Marks", ascending=False))
