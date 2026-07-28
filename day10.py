# ==========================================
# DAY 10 - EXPORT DATA
# ==========================================

import pandas as pd

print("===================================")
print("DAY 10 - EXPORT DATA")
print("===================================")

# Load Dataset
df = pd.read_csv("amazon.csv")

# ==========================================
# DATA CLEANING
# ==========================================

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Fill missing values
df.fillna("Unknown", inplace=True)

# ==========================================
# EXPORT CLEANED DATASET
# ==========================================

df.to_csv("amazon_cleaned.csv", index=False)

print("\nCleaned dataset exported successfully!")

print("\nOriginal Dataset Shape :", df.shape)

print("\nSaved File : amazon_cleaned.csv")

print("\n===================================")
print("DAY 10 COMPLETED SUCCESSFULLY")
print("===================================")