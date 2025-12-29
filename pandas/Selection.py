import pandas as pd

df = pd.read_csv("data.csv",index_col="Name")
#   this all was in column section


# print(df["Name"].to_string())
# print(df)
# print(df["Height"].to_string())
# print(df["Weight"].to_string())


# print(df[["Name","Weight","Height"]].to_string()) ==> all in one 





# this all is in row sections

# print(df.loc["Charizard":"Rattata",["Height","Weight"]])
print(df.iloc[0:11:2,0:3]) #using slicing method