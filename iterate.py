import pandas as pd
import numpy as np
import time

# Sample DataFrame
df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Age": [23, 34, 29],
    "Salary": [50000, 60000, 55000]
})

print("Original DataFrame:\n", df, "\n")

# -------------------------------------------------------------
# 1. iterrows()
# Returns: index + row as Series
# Pros: Easy to use
# Cons: Slow, dtype conversion
# -------------------------------------------------------------
print("Using iterrows():")
for index, row in df.iterrows():
    print(index, row["Name"], row["Age"])
print()

# -------------------------------------------------------------
# 2. itertuples()
# Returns: namedtuples (faster than iterrows)
# Pros: Keeps datatypes, faster
# Cons: Access via attributes, not dict-like
# -------------------------------------------------------------
print("Using itertuples():")
for row in df.itertuples(index=True, name="Person"):
    print(row.Index, row.Name, row.Age)
print()

# -------------------------------------------------------------
# 3. apply() (row/column wise)
# Pros: More efficient than iterrows for transformations
# Cons: Slower than vectorization
# -------------------------------------------------------------
print("Using apply():")
df["Age_plus_5"] = df["Age"].apply(lambda x: x + 5)
print(df, "\n")

# -------------------------------------------------------------
# 4. map() (Series only)
# Pros: Best for single column transformations
# Cons: Only works on Series
# -------------------------------------------------------------
print("Using map():")
df["Name_length"] = df["Name"].map(len)
print(df, "\n")

# -------------------------------------------------------------
# 5. applymap() (element-wise across DataFrame)
# Pros: Works for every element
# Cons: Slower than vectorized operations
# -------------------------------------------------------------
print("Using applymap():")
df2 = df[["Age", "Salary"]].applymap(lambda x: x * 2)
print(df2, "\n")

# -------------------------------------------------------------
# 6. Vectorization (Preferred)
# Pros: Fastest, clean, uses NumPy under the hood
# Cons: Limited to expressible operations
# -------------------------------------------------------------
print("Using Vectorization:")
df["Salary_in_lakhs"] = df["Salary"] / 100000
print(df, "\n")

# -------------------------------------------------------------
# 7. Loop with iloc
# Pros: Explicit index-based
# Cons: Very slow, not Pandas-idiomatic
# -------------------------------------------------------------
print("Using iloc in loop:")
for i in range(len(df)):
    print(df.iloc[i, 0], df.iloc[i, 1])
print()

# -------------------------------------------------------------
# Benchmarking Performance
# -------------------------------------------------------------
print("Benchmarking Different Iteration Methods on 10000 rows:")

big_df = pd.DataFrame({
    "col1": np.random.randint(1, 100, 10000),
    "col2": np.random.randint(1, 100, 10000)
})

# iterrows
start = time.time()
for _, row in big_df.iterrows():
    _ = row["col1"] + row["col2"]
print("iterrows():", time.time() - start, "seconds")

# itertuples
start = time.time()
for row in big_df.itertuples():
    _ = row.col1 + row.col2
print("itertuples():", time.time() - start, "seconds")

# apply
start = time.time()
_ = big_df.apply(lambda x: x["col1"] + x["col2"], axis=1)
print("apply():", time.time() - start, "seconds")

# vectorization
start = time.time()
_ = big_df["col1"] + big_df["col2"]
print("vectorization:", time.time() - start, "seconds")


