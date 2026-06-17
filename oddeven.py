import pandas as pd
data={"age":[19,None,90],
      "name":["akash","arun","manish"],
      "class":["XII","XI","IX"]}
df=pd.DataFrame(data)



df.fillna({"age" : df["age"].mean()},inplace=True)
print(df)











