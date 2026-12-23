import pandas as pd
import numpy as np

df = pd.read_csv("marks.csv")
subjects = ["Maths", "Python", "DBMS"]
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1).round(2)

print(df.sort_values("Total", ascending=False))
print("\nTopper:", df.loc[df["Total"].idxmax(), "Name"])
