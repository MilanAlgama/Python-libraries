import pandas as pd

# Data cleaning = the pocess of fixing/removing:
#                 incomplete, incorrect, or irrelevant data.
#                 ~75% of work done with pandas is data cleaning

df = pd.read_csv("Pandas\data.csv")

# 1. Drop irrelevant columns
df = df.drop(columns=["Legendary", "No"])

# 2. Handle missing data
df = df.dropna(subset=["Type2"])
df = df.fillna({"Type2": "None"})

# 3.Fix inconsistent values
df["Type1"] = df["Type1"].replace({"Grass": "GRASS",
                                   "Fire": "FIRE",
                                   "Water": "WATER"})

# 4. Standarize text
df["Name"] = df["Name"].str.lower() # make all the characters lowercase

# 5. Fix data types
df["Legendary"] = df["Legendary"].astype(bool) # Make all the 1s and 0s to boolean values

# 6. Remove duplicate values
df = df.drop_duplicates()


print(df.to_string())