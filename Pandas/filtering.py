import pandas as pd

df = pd.read_csv("pandas/data.csv")

# Filtering = keeping the row that match a condition

tall_pokemon = df[df["Height"] >= 2]
heavy_pokemon = df[df["Weight"] > 100]
legendary_pokemon = df[df["Legendary"] == 1] # Boolean values can be use instead of legendary value

water_pokemon = df[(df["Type1"] == "Water") |
                   (df["Type2"] == "Water")]

ff_pokemon = df[(df["Type1"] == "Fire") &
                (df["Type2"] == "Flying")]

print(tall_pokemon)
print(heavy_pokemon)
print(legendary_pokemon)
print(water_pokemon)
print(ff_pokemon)