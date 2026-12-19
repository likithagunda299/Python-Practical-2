
import pandas as pd
import numpy as np

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# 1. Load the dataset
df = pd.read_csv(os.path.join(BASE_DIR, "sales.csv"))

print("\nORIGINAL DATASET")
print(df)


# 2. Inspect dataset structure
print("\nDATASET INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())


# 3. Data cleaning

# Remove duplicate records
df = df.drop_duplicates()

# Fill missing quantity with 0
df["Quantity"] = df["Quantity"].fillna(0)

# Fill missing price with average price
df["Price"] = df["Price"].fillna(df["Price"].mean())

# Correct data types
df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(float)


print("\nCLEANED DATASET")
print(df)


# 4. Calculate sales amount
df["TotalSales"] = df["Quantity"] * df["Price"]


# Filtering
print("\nELECTRONICS PRODUCTS")
print(df[df["Category"] == "Electronics"])


# Sorting
print("\nSORTED BY TOTAL SALES")
print(df.sort_values(by="TotalSales", ascending=False))


# Grouping and aggregation
print("\nCATEGORY-WISE SALES")
print(df.groupby("Category")["TotalSales"].sum())


# 5. NumPy vectorised calculation

quantities = np.array(df["Quantity"])
prices = np.array(df["Price"])

vectorized_result = quantities * prices

print("\nNUMPY VECTORIZED RESULT")
print(vectorized_result)


# 6. Equivalent calculation using Python loop

loop_result = []

for i in range(len(quantities)):
    total = quantities[i] * prices[i]
    loop_result.append(total)

print("\nPYTHON LOOP RESULT")
print(loop_result)


# Compare results
print("\nCOMPARISON")
print("NumPy and Python loop results are equal:",
      np.allclose(vectorized_result, loop_result))


# Save cleaned dataset
df.to_csv(os.path.join(BASE_DIR, "cleaned_sales.csv"), index=False)

print("\nCleaned dataset saved successfully!")
