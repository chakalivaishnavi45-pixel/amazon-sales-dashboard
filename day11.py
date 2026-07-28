# ==========================================
# DAY 11 - BUSINESS INSIGHTS
# ==========================================

import pandas as pd

print("===================================")
print("DAY 11 - BUSINESS INSIGHTS")
print("===================================")

# Load Dataset
df = pd.read_csv(r"C:\Users\cvais\Downloads\amazon.csv\amazon.csv")

# Convert rating column to numeric
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# Business Insights
print("\nBUSINESS INSIGHT REPORT")
print("-----------------------------------")

print("1. The dataset contains", len(df), "products listed on Amazon.")

print("2. The average product rating is",
      round(df['rating'].mean(), 2),
      "which indicates overall positive customer satisfaction.")

print("3. The highest product rating in the dataset is",
      df['rating'].max())

print("4. The lowest product rating in the dataset is",
      df['rating'].min())

print("5. Many products offer significant discounts, showing that discounts are widely used as a sales strategy.")

print("6. Products with more ratings and reviews tend to be more popular among customers.")

print("7. Electronic accessories such as cables, chargers, earphones, and adapters appear frequently in the dataset.")

print("\n-----------------------------------")
print("CONCLUSION")
print("-----------------------------------")

print("Customer ratings, reviews, and discounts play an important role in product performance.")
print("The dataset indicates strong customer interest in electronic accessories.")

print("\n===================================")
print("DAY 11 COMPLETED SUCCESSFULLY")
print("===================================")