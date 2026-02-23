# Lesson 1: Python Basics
# Lines that start with # are comments. Python ignores them.

print("Hello! This is Python.")

# Variables (named boxes)
x = 5
y = 2
a = 10
b = 3

print("x is", x)
print("y is", y)

# Math with numbers
sum_value = x + y
difference = x - y
product = x * y
quotient = x / y  # / gives a decimal result (float)

print("sum:", sum_value)
print("difference:", difference)
print("product:", product)
print("quotient:", quotient)

# Types (what kind of value it is)
name = "Daniel"      # str (text)
age = 30             # int (whole number)
height = 5.9         # float (decimal)
is_student = False   # bool (True/False)
city = "Colorado Springs"
is_weekend = True

print("name:", name)
print("age:", age)
print("height:", height)
print("is_student:", is_student)

print("Type of name is", type(name))
print("Type of age is", type(age))
print("Type of height is", type(height))
print("Type of is_student is", type(is_student))

print(a+b)
print(a-b)
print(a*b)
print(a/b)

print("I live in " + city)
print(type(weekend))
print("5"+"5")
print(5+5)