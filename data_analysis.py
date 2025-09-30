import pandas as pd
import numpy as np
print(pd.__version__)
print(np.__version__)
print("sid is great ")
df = pd.read_csv("data.csv")
print(df.head())
