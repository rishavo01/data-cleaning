import numpy as np

ages = np.array([[12,23,34,54,78,34,56,54,21],
                 [45,23,67,89,25,68,96,34,24]])

childs = ages[ages >= 20]
# adults = ages[(ages >= 30) & (ages<=65)]

adults = np.where(ages >=40 ,ages,-1)

even = ages[ages % 2 ==0]
odds = ages[ages % 2 !=0]

# print(even)
# print(odds)

# print(childs)
print(adults)