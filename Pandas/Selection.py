import pandas as pd

df = pd.read_csv("Pandas\data.csv")

# Selection By Column
# to_string() use to print all the columns
print(df["Name"].to_string())
print(df["Height"].to_string())
print(df["Weight"].to_string())

# Multiple columns
print(df[["Name", "Height", "Weight"]].to_string()) 

print()

# Selection by rows
print(df.loc[0])
print()

#Make Name as the index column to make selection easier
df_Nam = pd.read_csv("Pandas\data.csv", index_col="Name") 
print(df_Nam.loc["Pikachu"])

# To find by selective columns
print(df_Nam.loc["Charizard", ["Height", "Weight"]]) 

# To print the data of selective coulmns from selective rows
print(df_Nam.loc["Charizard":"Blastoise", ["Height", "Weight"]]) 

print(df_Nam.iloc[0:11:2, 0:3]) # [row slicing, column slicing]

# Exercise
pokemon = input("Enter a Pokemon name: ")

try:
    print(df_Nam.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")