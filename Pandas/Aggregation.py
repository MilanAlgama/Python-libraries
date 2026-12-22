import pandas as pd

# aggregate functions = Reduces a set of values into a single summary value
#                       Used to summaize and analyze data
#                       Often used with the groupby() function

df = pd.read_csv("Pandas\data.csv")

# Find those aggregate functons in numeric columns and apply for Whole dataframe
print(df.mean(numeric_only=True)) 

print(df.sum(numeric_only=True))

print(df.min(numeric_only=True))

print(df.max(numeric_only=True))

print(df.count())

print()

# single column aggregation
print(df["Height"].mean()) 

print(df["Height"].sum())

print(df["Height"].min())

print(df["Height"].max())

print(df["Height"].count())

print()

# Use groupby() function
group = df.groupby("Type1")

print(group["Height"].mean())

print(group["Height"].sum())

print(group["Height"].min())

print(group["Height"].max())

print(group["Height"].count())