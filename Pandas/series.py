import pandas as pd

# Pandas Version
print(pd.__version__)

# Series = A pandas 1-Dimensional labeled array that can hold any data type
#          Think of it like a single column in a spreadsheet (1-Dimensional)

data = [100,102,104, 200, 202]
series = pd.Series(data) #Series is a constructor not a function
print(series)

dataFloat = [100.1,102.2,104.5]
series = pd.Series(data) 
print(series)

# Data type is bool
dataBool = [True, False, True]
series = pd.Series(data)
print(series)
print()

# To give custom indexing
series = pd.Series(data, index=["a", "b", "c", "d", "e"])
print(series)

print(series.loc["a"]) # return the value of the given index

series.loc["c"] = 200 # Change the value of "c" to 200
print(series)

print(series.iloc[1]) # Returns the value with the integer location 

# Filtering
print(series[series >= 200])


#Dictionary
calories = {"Day 1": 1750, "Day 2": 2100, "Day 3": 1700}
series_dic = pd.Series(calories)
print(series_dic)

series_dic.loc["Day 3"] += 500
print(series_dic)