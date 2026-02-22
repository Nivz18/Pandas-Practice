import pandas as pd

df = pd.DataFrame({
    "A": [10, 20, 30, 40],
    "B": [5, 10, 15, 20],
    "C": ["x", "y", "z", "w"]
})

print(df.iloc[1:3, 0:2])

print(df[df["A"] > 20])

df["D"] = df["A"] + df["B"]
print(df[["A", "B", "D"]])

print(df.loc[2, "C"])
print(df.iloc[2, 2])


data = pd.DataFrame({
    "Team": ["A", "A", "B", "B", "A"],
    "Score": [10, 20, 30, 40, 50]
})
print(data.groupby("Team").mean())

print(df.sort_values(by="B", ascending=False))




df2 = pd.DataFrame({
    "X": [1, 2, None, 4],
    "Y": [10, None, 30, 40]
})

print(df2.fillna(0))
print(df2.dropna())


df3 = pd.DataFrame({"X": [1, 2, 2, 3, 3, 3]})
print(df3.drop_duplicates())
print(df3.duplicated())


sales = pd.DataFrame({
    "Region": ["North", "South", "North", "South", "East"],
    "Product": ["A", "A", "B", "B", "A"],
    "Sales": [100, 150, 200, 250, 300]
})

print(sales.pivot_table(values="Sales", index="Region", columns="Product", aggfunc="sum", fill_value=0))