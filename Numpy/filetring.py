import numpy as np

# Filtering = Refers to the process of selecting elements from an array
#             that match a given condition 

ages = np.array([[21, 17, 23, 15, 20, 21, 17, 19],
                 [30, 26, 11, 16, 34, 23, 29, 18]]) 

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 30)]
seniors = ages[ages % 2 == 0]
youngers = np.where(ages <= 18, ages, 0) #(Condition, array, value to fill blank places)

print(teenagers)
print(adults)
print(youngers)