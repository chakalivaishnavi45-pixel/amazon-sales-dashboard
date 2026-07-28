# ==========================================
# DAY 7 - DATA ANALYSIS
# ==========================================

import pandas as pd

print("===================================")
print("DAY 7 - DATA ANALYSIS")
print("===================================")

# Load Dataset
df = pd.read_csv("amazon.csv")

# Convert rating_count to numeric
df['rating_count'] = pd.to_numeric(df['rating_count'], errors='coerce')

# ==========================================
# TOTAL
# ==========================================

print("\n1. TOTAL RATING COUNT")
print(df['rating_count'].sum())

# ==========================================
# AVERAGE
# ==========================================

print("\n2. AVERAGE RATING COUNT")
print(df['rating_count'].mean())

# ==========================================
# MINIMUM
# ==========================================

print("\n3. MINIMUM RATING COUNT")
print(df['rating_count'].min())

# ==========================================
# MAXIMUM
# ==========================================

print("\n4. MAXIMUM RATING COUNT")
print(df['rating_count'].max())

# ==========================================
# COUNT
# ==========================================

print("\n5. TOTAL RECORDS")
print(df['rating_count'].count())

# ==========================================
# BUSINESS INSIGHTS
# ==========================================

print("\n6. BUSINESS INSIGHTS")

print("Most Reviewed Product Count :", df['rating_count'].max())
print("Least Reviewed Product Count:", df['rating_count'].min())
print("Average Reviews Per Product :", round(df['rating_count'].mean(), 2))

# ==========================================
# FINAL OUTPUT
# ==========================================

print("\n===================================")
print("DAY 7 COMPLETED SUCCESSFULLY")
print("===================================")