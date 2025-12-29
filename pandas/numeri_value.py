import pandas as pd 

df = pd.read_csv("data.csv")

# print(df.mean(numeric_only=True))     ===> this was for whole dataFrame
# print(df.min(numeric_only=True))
# print(df.max(numeric_only=True))
# print(df.sum(numeric_only=True))



#this is for single data frame

# print(df["Weight"].mean())
# print(df["Weight"].max())
# print(df["Weight"].min())
# print(df["Weight"].count())


# this for group type

group = df.groupby("Type1")

print(group["Height"].mean())
print(group["Height"].sum())
print(group["Height"].max())
print(group["Height"].min())
print(group["Height"].count())