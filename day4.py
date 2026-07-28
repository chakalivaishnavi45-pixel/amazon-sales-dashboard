# ==========================================
# DAY 4 - PANDAS BASICS
# ==========================================

import pandas as pd

print("===================================")
print("DAY 4 - PANDAS BASICS")
print("===================================")

# Load Amazon Sales Dataset
df = pd.read_csv("amazon.csv")
# Display first 5 rows
print("\n1. FIRST 5 ROWS")
print(df.head())

# Display last 5 rows
print("\n2. LAST 5 ROWS")
print(df.tail())

# Display column names
print("\n3. COLUMN NAMES")
print(df.columns)

# Display dataset shape
print("\n4. DATASET SHAPE")
print(df.shape)

# Display dataset information
print("\n5. DATASET INFORMATION")
df.info()

print("\n===================================")
print("DAY 4 COMPLETED SUCCESSFULLY")
print("===================================")