import pandas as pd

# import .csv file
df = pd.read_csv("Pandas\data.csv") # Enter the relative path of the csv file
print(df) # Print 1st 5 records and the last 5 records
print(df.to_string()) # Print the all the records
print()
print()


# import JSON file
json = pd.read_json("Pandas\data.json")
print(json.to_string())