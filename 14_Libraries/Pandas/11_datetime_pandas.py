import pandas as pd

df = pd.DataFrame({
    "Date": pd.to_datetime(["2024-01-01", "2024-01-05"])
})

df["Day"] = df["Date"].dt.day
print(df)
 