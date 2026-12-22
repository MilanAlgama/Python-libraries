import pandas as pd

# DataFrame = A tabular data structure with rows and columns. (2 Dimensional)
#             similar to an Excel spreadsheet  

data = {"Name": ["Milan", "Harsha", "Algama"],
        "Age": [30, 23, 17]
        }

df = pd.DataFrame(data, index=["Emp 1", "Emp 2", "Emp 3"])#DataFrame is a constructor
print(df)

print(df.loc["Emp 1"])
print(df.iloc[2])

# Add a new column
df["Job"] = ["Cook", "N/A", "Cashier"]
print(df)
print()

# Add a new row
new_row = pd.DataFrame([{"Name": "Sandy", "Age": 28, "Job":"Engineer"}],
                       index=["Emp 4"])
df = pd.concat([df, new_row]) # Use concat() function to add row to a data frame
print(df)