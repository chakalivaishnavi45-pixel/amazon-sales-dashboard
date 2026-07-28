# ====================================
# DAY 2 - PYTHON BASICS
# ====================================

# ====================================
# VARIABLES
# ====================================

print("===== VARIABLES =====")

name = "Vaishnavi"
age = 20
height = 5.4

print(name)
print(age)
print(height)

# ====================================
# DATA TYPES
# ====================================

print("\n===== DATA TYPES =====")

num = 10              # int
price = 99.99         # float
course = "Python"     # str
is_student = True     # bool

fruits = ["Apple", "Banana", "Mango"]       # list
numbers = (10, 20, 30)                      # tuple
colors = {"Red", "Green", "Blue"}           # set

student = {
    "name": "Vaishnavi",
    "age": 20,
    "course": "Data Science"
}

print(type(num))
print(type(price))
print(type(course))
print(type(is_student))
print(type(fruits))
print(type(numbers))
print(type(colors))
print(type(student))

# ====================================
# OPERATORS
# ====================================

print("\n===== OPERATORS =====")

a = 10
b = 3

# Arithmetic Operators
print("\nArithmetic Operators")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

# Comparison Operators
print("\nComparison Operators")
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# Logical Operators
print("\nLogical Operators")
print(True and False)
print(True or False)
print(not True)

# Assignment Operators
print("\nAssignment Operators")

x = 10

x += 5
print("x += 5 :", x)

x -= 2
print("x -= 2 :", x)

x *= 3
print("x *= 3 :", x)

x /= 2
print("x /= 2 :", x)

# Membership Operators
print("\nMembership Operators")

print("Apple" in fruits)
print("Orange" not in fruits)

# Identity Operators
print("\nIdentity Operators")

m = [1, 2, 3]
n = m
p = [1, 2, 3]

print(m is n)
print(m is p)
print(m is not p)

# ====================================
# CONDITIONAL STATEMENTS
# ====================================

print("\n===== CONDITIONAL STATEMENTS =====")

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
else:
    print("Grade C")

# Nested If
age = 20

if age >= 18:
    if age >= 21:
        print("Eligible for all activities")
    else:
        print("Adult")
else:
    print("Minor")

# ====================================
# LOOPS
# ====================================

print("\n===== FOR LOOP =====")

for i in range(1, 6):
    print(i)

print("\n===== WHILE LOOP =====")

count = 1

while count <= 5:
    print(count)
    count += 1

# Break
print("\n===== BREAK =====")

for i in range(1, 10):
    if i == 5:
        break
    print(i)

# Continue
print("\n===== CONTINUE =====")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# ====================================
# FUNCTIONS
# ====================================

print("\n===== FUNCTIONS =====")

# Simple Function
def greet():
    print("Hello Data Science")

greet()

# Function with Parameters
def welcome(name):
    print("Welcome", name)

welcome("Vaishnavi")

# Function with Return
def add(a, b):
    return a + b

result = add(10, 20)

print("Addition Result:", result)

# ====================================
# DAY 2 COMPLETED
# ====================================

print("\n===== DAY 2 COMPLETED SUCCESSFULLY =====")