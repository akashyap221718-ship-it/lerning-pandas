import pandas as pd
df=pd.read_csv("akash.csv")
df=df[(df["Science_Score"]>50) & (df["Age"]>19)]
print(df.describe())
print("df of students")
print(df.columns)
print(df["Math_Score"].mean())
print(df)