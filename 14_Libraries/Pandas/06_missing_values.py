import pandas as pd
import numpy as np

df = pd.DataFrame({
    "A": [1, 2, None],
    "B": [4, None, 6]
})

print(df.fillna(0))
