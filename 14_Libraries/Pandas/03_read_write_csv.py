import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "data.csv")

df = pd.read_csv(csv_path)
print(df)

df.to_csv(os.path.join(BASE_DIR, "output.csv"), index=False)

