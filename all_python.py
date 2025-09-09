# Python Basics - One File Summary

# 1. Variables and Data Types
x = 10               # integer
y = 3.14             # float
name = "Akash"       # string
is_active = True     # boolean

print(x, y, name, is_active)

# 2. Type Checking and Casting
print(type(x))             # <class 'int'>
print(str(x))              # "10"
print(int("5") + 1)        # 6

# 3. Operators
a, b = 5, 2
print(a + b)   # 7
print(a - b)   # 3
print(a * b)   # 10
print(a / b)   # 2.5
print(a // b)  # 2 (floor division)
print(a % b)   # 1 (modulo)
print(a ** b)  # 25 (exponent)

# 4. Strings
text = "Hello Python"
print(text.lower())
print(text.upper())
print(text[0:5])     # Slicing
print(len(text))

# 5. Lists
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
fruits.remove("banana")
print(fruits)
print(fruits[1])

# 6. Tuples (Immutable)
colors = ("red", "green", "blue")
print(colors[0])

# 7. Sets (Unique, Unordered)
nums = {1, 2, 2, 3}
nums.add(4)
print(nums)

# 8. Dictionaries (Key-Value Pairs)
person = {"name": "Akash", "age": 25}
print(person["name"])
person["city"] = "Chennai"
print(person)

# 9. If-Else Conditions
age = 20
if age >= 18:
    print("Adult")
else:
    print("Minor")

# 10. Loops

# for loop
for i in range(3):
    print("Loop", i)

# while loop
count = 0
while count < 3:
    print("Count:", count)
    count += 1

# 11. Functions
def greet(name):
    return f"Hello, {name}!"

print(greet("Akash"))

# 12. Exception Handling
try:
    num = int("abc")
except ValueError:
    print("Invalid number!")

# 13. File Handling
with open("sample.txt", "w") as f:
    f.write("Hello file!")

with open("sample.txt", "r") as f:
    print(f.read())

# 14. List Comprehension
squares = [i*i for i in range(5)]
print(squares)

# 15. Class and Object
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def show(self):
        print(f"{self.brand} - {self.year}")

c1 = Car("Toyota", 2020)
c1.show()

# 16. Importing Modules
import math
print(math.sqrt(16))

# 17. Lambda Function
double = lambda x: x * 2
print(double(5))

# 18. Enumerate & Zip
items = ['a', 'b', 'c']
for index, value in enumerate(items):
    print(index, value)

names = ["Tom", "Jerry"]
scores = [90, 85]
for name, score in zip(names, scores):
    print(name, score)

# 19. Global vs Local
global_var = 5

def modify():
    global global_var
    global_var += 1

modify()
print(global_var)

# 20. Pass, break, continue
for i in range(5):
    if i == 2:
        continue
    elif i == 4:
        break
    else:
        pass
    print("i =", i)
