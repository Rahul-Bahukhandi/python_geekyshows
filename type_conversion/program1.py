# Type-Coversion: Type Conversion is the process of changing a value from one data type to another data type.
age = '24'
age = int(age)

print(age)
print(type(age))
print("==============================================================")
# Implicit Type Conversion
# Implicit Type Conversion means Python automatically converts one data type into another data type without requiring the programmer to manually convert it.
# Example 1: Integer to Float
a = 10
b = 2.5

res = a + b
print(res)
print(type(res))
print("==============================================================")

# Example 2: Integer and Complex Number
a = 10
b = 5 + 3j

result = a + b

print(result)
print(type(result))
print("==============================================================")

# Important: Python does not automatically convert every data type.
# a = 10
# b = "20"

# result = a + b

# Because Python cannot automatically decide whether you want numerical addition (30) or string concatenation ("1020").

# Explicit Type Conversion
# Explicit Type Conversion means the programmer manually converts one data type into another using built-in conversion functions.
# It is also called Type Casting.

a = "100"

b = int(a)

print(b)
print(type(b))
print("==============================================================")

# A. Integer Conversion – int()
salary = "25000"

converted_salary = int(salary)

print(converted_salary)
print(type(converted_salary))
print("==============================================================")

# B. Float Conversion – float()
product_price = "499.99"

converted_price = float(product_price)

print(converted_price)
print(type(converted_price))
print("==============================================================")

# C. String Conversion – str()
employee_id = 101

converted_id = str(employee_id)

print(converted_id)
print(type(converted_id))
print("==============================================================")

# D. Boolean Conversion – bool()
a = 1
b = 0
c = ""
d = "Python"

print(bool(a))
print(bool(b))
print(bool(c))
print(bool(d))
print("==============================================================")

# E. List Conversion – list()
employee_name = "Rahul"

converted_name = list(employee_name)

print(converted_name)
print(type(converted_name))
print("==============================================================")

# F. Tuple Conversion – tuple()

employee_skills = ["Python", "SQL", "Flask"]

converted_skills = tuple(employee_skills)

print(converted_skills)
print(type(converted_skills))
print("==============================================================")

# G. Set Conversion – set()

product_categories = ["Electronics", "Clothing", "Electronics"]

converted_categories = set(product_categories)

print(converted_categories)
print(type(converted_categories))
print("==============================================================")