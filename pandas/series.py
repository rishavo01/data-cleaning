# import pandas as pd

# data=[100,101,102,103]

# series = pd.Series(data , index=["Rishav #1","Rishav #2", "Rishav #3", "Rishav #4"])


# print(series[series >= 101])


import pandas as pd

calories = {                      #Series is also called 1 deminsional array which just carry 1 column
    "Day 1" : 1750,
    "Day 2" : 2147,
    "Day 3" : 3000
} 

series =pd.Series(calories)

# series.loc["Day 3"] += 500 ==> adding 500 in day 3


# print(series.loc["Day 1"]) ==> accessing just Day 1 data


print(series[series >= 2000])
# print(series)
