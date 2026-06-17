import pandas as pd
data={"name":["akash", "manish","arun","chanchal"],
     "age":[19,19,21,22],
      "salary":[500,400,900,1200],
     "course":["btech","btech","BA","bca"]}
df=pd.DataFrame(data)


df["dubbleage"]=df["age"]*2
df["age"]=df["age"]*.5
df.insert(0,"name5",df["name"]+"a")
print(df)







