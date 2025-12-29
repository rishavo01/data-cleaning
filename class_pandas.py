import pandas as pd

df =pd.read_csv("titanic.csv")
df.head()

df.drop('Cabin',axis=1,inplace=True)

print(df)
# df.Embarked.mode()
# df.Embarked.fillna(df.Emarked.mode().iloc[0],inplace=True)
# df.Age


df.Age.dtype
df.Age =df.Age.astype('str')
df.Age.dtype
df.Age=df.Age.astype('float')
df.Age.dtype
df.Age.iloc[0]=25
print(df.Age)

df.duplicated.sum()

df.dr