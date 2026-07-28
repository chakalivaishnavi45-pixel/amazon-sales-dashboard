# ==========================================
# DAY 8 - DATA VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

print("===================================")
print("DAY 8 - DATA VISUALIZATION")
print("===================================")

# Load Dataset
df = pd.read_csv(r"C:\Users\cvais\Downloads\amazon.csv\amazon.csv")

# Convert rating to numeric
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# Remove missing ratings
df = df.dropna(subset=['rating'])

# Take first 10 products
top10 = df.head(10)

# ==========================================
# 1. BAR CHART
# ==========================================

plt.figure(figsize=(10, 5))
plt.bar(top10['product_id'], top10['rating'])

plt.title("Product Ratings - Bar Chart")
plt.xlabel("Product ID")
plt.ylabel("Rating")
plt.xticks(rotation=90)

plt.tight_layout()
plt.show()

# ==========================================
# 2. LINE CHART
# ==========================================

plt.figure(figsize=(10, 5))
plt.plot(top10['rating'], marker='o')

plt.title("Product Ratings - Line Chart")
plt.xlabel("Product Number")
plt.ylabel("Rating")

plt.tight_layout()
plt.show()

# ==========================================
# 3. PIE CHART
# ==========================================

rating_counts = df['rating'].value_counts().head(5)

plt.figure(figsize=(7, 7))
plt.pie(
    rating_counts,
    labels=rating_counts.index,
    autopct='%1.1f%%'
)

plt.title("Ratings Distribution")
plt.show()

# ==========================================
# DAY 8 COMPLETED
# ==========================================

print("\nCharts created successfully!")
print("DAY 8 COMPLETED SUCCESSFULLY")