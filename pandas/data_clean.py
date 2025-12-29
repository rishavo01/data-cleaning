import pandas as pd

# Data cleaning is the process of fixing / removing incomplete,incorrect,or irrelevent data
#  and the main part is about pandas the 75 % work done using pandas
df = pd.read_csv("data.csv")


# 1 drop irreleveant columns

# df = df.drop(columns=["Type2","Weight"])


# 2 Handle missing data 

# df = df.dropna(subset=["Type1"])
# df = df.fillna({
#     "Type2": "None"
# })


# 3 Fix inconsistent values

# df["Type1"] = df["Type1"].replace({
#     "Grass":"GRASS",
#     "Fire": "FIRE", 
#     "Water":"WATER"
# })

# 4.standardize text

# df["Name"] = df["Name"].str.upper()

# Fix the data types
# df["Legendary"] = df["Legendary"].astype(bool)

# 6. removing duplicates values

df =  df.drop_duplicates() 


print(df.to_string())