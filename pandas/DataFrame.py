import pandas as pd

# DataFrame ==> it is also called 2 dimensional like Excel spreadsheet

Data = {
    "Name":["Rishav", "Shubham","spongebob"],
    "Age":[19,13,15]
}
df = pd.DataFrame(Data,index=["1.Employee","2.Employee","3.Employee"])


# Adding new column

df["JOBS"] = ["N/A","Cook","Programmer"]


# now adding new row
new_row = pd.DataFrame(
    [{"Name":"Sandy","Age":34,"JOBS":"cashier"},
     {"Name":"Rahul","Age":50,"JOBS":"Manger"}],
    index=["5.Employee","6.Employee"])
df = pd.concat([df , new_row])
print(df)

# print(df.loc["3.Employee"]) this is property for loc

# print(df.iloc[2]) this is proprty for iloc