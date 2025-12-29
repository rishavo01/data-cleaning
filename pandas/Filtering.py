import pandas as pd
# Filtering  it mean matching condtion on row and unmatch condtion delete
df = pd.read_csv("data.csv")

tall_pokemon =df[df["Height"] >= 3]
heavy_pokemon = df[df["Weight"] >= 100]
Legendary_pokemon = df[df["Legendary"] == True]
Grass_pokemon = df[(df["Type1"] == "Grass") | 
                   (df["Type2"] =="Grass")]

ff_pokemon = df[(df["Type1"] == "Poison") &
                (df["Type2"] == "Ground")]

# print(tall_pokemon)
print(ff_pokemon.to_string())