import requests
import pandas as pd
import matplotlib.pyplot as plt

data = requests.get("https://jsonplaceholder.typicode.com/posts").json()
df = pd.DataFrame(data)

df['userId'].value_counts().plot(kind='bar')
plt.show()
