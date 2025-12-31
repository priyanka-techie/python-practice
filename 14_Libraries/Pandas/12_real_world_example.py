import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Attendance": [80, 60, 90]
})

print(df[df["Attendance"] >= 75])
