# ==========================================
# DAY 3 - NUMPY FUNDAMENTALS
# ==========================================

import numpy as np

print("===== DAY 3 NUMPY =====")

# ==========================================
# 1. CREATE ARRAYS
# ==========================================

print("\n1. CREATE ARRAYS")

arr1 = np.array([10, 20, 30, 40, 50])

print("Array:", arr1)

# ==========================================
# 2. ARRAY INFORMATION
# ==========================================

print("\n2. ARRAY INFORMATION")

print("Dimensions :", arr1.ndim)
print("Shape      :", arr1.shape)
print("Size       :", arr1.size)
print("Data Type  :", arr1.dtype)

# ==========================================
# 3. MATHEMATICAL OPERATIONS
# ==========================================

print("\n3. MATHEMATICAL OPERATIONS")

a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

print("Array A:", a)
print("Array B:", b)

print("Addition       :", a + b)
print("Subtraction    :", b - a)
print("Multiplication :", a * b)
print("Division       :", b / a)

# ==========================================
# 4. SCALAR OPERATIONS
# ==========================================

print("\n4. SCALAR OPERATIONS")

print("Add 10      :", a + 10)
print("Multiply 2  :", a * 2)
print("Square      :", a ** 2)
print("Cube        :", a ** 3)

# ==========================================
# 5. STATISTICAL FUNCTIONS
# ==========================================

print("\n5. STATISTICAL FUNCTIONS")

numbers = np.array([5, 10, 15, 20, 25])

print("Numbers :", numbers)

print("Sum     :", np.sum(numbers))
print("Mean    :", np.mean(numbers))
print("Max     :", np.max(numbers))
print("Min     :", np.min(numbers))
print("Median  :", np.median(numbers))
print("Std Dev :", np.std(numbers))

# ==========================================
# 6. ARRAY INDEXING
# ==========================================

print("\n6. ARRAY INDEXING")

print("First Element :", arr1[0])
print("Last Element  :", arr1[-1])
print("Third Element :", arr1[2])

# ==========================================
# 7. ARRAY SLICING
# ==========================================

print("\n7. ARRAY SLICING")

print("First 3 Elements :", arr1[:3])
print("Last 2 Elements  :", arr1[-2:])
print("Middle Elements  :", arr1[1:4])

# ==========================================
# 8. 2D ARRAY
# ==========================================

print("\n8. TWO-DIMENSIONAL ARRAY")

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(matrix)

print("Shape :", matrix.shape)
print("Rows  :", matrix.shape[0])
print("Cols  :", matrix.shape[1])

# ==========================================
# 9. SPECIAL ARRAYS
# ==========================================

print("\n9. SPECIAL ARRAYS")

print("\nZeros Array")
print(np.zeros((2, 3)))

print("\nOnes Array")
print(np.ones((2, 3)))

# ==========================================
# 10. RANGE ARRAY
# ==========================================

print("\n10. RANGE ARRAY")

range_array = np.arange(1, 11)

print(range_array)

# ==========================================
# 11. RESHAPE ARRAY
# ==========================================

print("\n11. RESHAPE ARRAY")

arr = np.arange(1, 13)

reshaped = arr.reshape(3, 4)

print(reshaped)

# ==========================================
# 12. ARRAY CALCULATIONS
# ==========================================

print("\n12. ARRAY CALCULATIONS")

sales = np.array([1000, 1200, 900, 1500, 2000])

print("Sales :", sales)

print("Total Sales   :", np.sum(sales))
print("Average Sales :", np.mean(sales))
print("Highest Sales :", np.max(sales))
print("Lowest Sales  :", np.min(sales))

# ==========================================
# DAY 3 COMPLETED
# ==========================================

print("\n===== DAY 3 COMPLETED SUCCESSFULLY =====")