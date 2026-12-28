# Task 17: Employee Age Verification
# Scenario: A company has an age requirement of 18 years for employees.
# Calculate:
# 1. Is the employee age equal to the minimum age?
# 2. Is the employee age greater than the minimum age?
# 3. Is the employee age less than the minimum age?

employee_age = 24
minimum_age = 18

age_equal_to = (employee_age == minimum_age)
age_greater_than = (employee_age > minimum_age)
age_less_than = (employee_age < minimum_age)

print(f"Is age equal to the minimum_age: {age_equal_to}")
print(f"Is employee age is greater than the minimum age: {age_greater_than}")
print(f"Is the employee age less than the minimum age: {age_less_than}")
print(f"==============================================================================")

# Task 18 : Bank Account Balance
# Scenario: A bank customer has a balance of ₹25,000.
# Calculate:
# 1. Is the balance equal to the minimum balance?
# 2. Is the balance not equal to the minimum balance?
# 3. Is the balance greater than or equal to the minimum balance?
# 4. Is the balance less than or equal to ₹25,000?    

account_balance = 25000
minimum_balance = 10000

balance_equal_to = (account_balance == minimum_balance)
balance_not_equal_to = (account_balance != minimum_balance)
balance_greater_than = (account_balance >= minimum_balance)
balance_less_than = (account_balance <= 25000)

print(f"Is the balance equal to the minimum balance:{balance_equal_to}")
print(f"Is the balance not equal to the minimum balance:{balance_not_equal_to}")
print(f"Is the balance greater than or equal to the minimum balance:{balance_greater_than}")
print(f"Is the balance less than or equal to ₹25,000:{balance_less_than}")
print(f"===========================================================================================")

# Task 19: Product Price Comparison
# Scenario: Two stores sell the same laptop at different prices.
# Calculate:
# 1. Is Store A's price equal to Store B's price?
# 2. Is Store A's price greater than Store B's price?
# 3. Is Store A's price less than Store B's price?
# 4. Are the two prices different?

store_a_price = 55000
store_b_price = 52000

price_equal_to = (store_a_price == store_b_price)
price_greater_than = (store_a_price > store_b_price)
price_less_than = (store_a_price < store_b_price)
price_not_equal_to = (store_a_price != store_b_price)

print(f"1. Is Store A's price equal to Store B's price: {price_equal_to}")
print(f"2. Is Store A's price greater than Store B's price: {price_greater_than}")
print(f"3. Is Store A's price less than Store B's price: {price_less_than}")
print(f"4. Are the two prices different: {price_not_equal_to}")
print(f"=========================================================================")

# Task 20: Student Examination Marks
# Scenario: A student scores 65 marks. The passing marks are 40.
# Calculate:
# 1. Are the marks equal to passing marks?
# 2. Are the marks greater than passing marks?
# 3. Are the marks less than passing marks?
# 4. Are the marks less than or equal to maximum marks?

student_marks = 65
passing_marks = 40
maximum_marks = 100

marks_equal_to = (student_marks == passing_marks)
marks_greater_than = (student_marks > passing_marks)
marks_less_than = (student_marks < passing_marks)
marks_less_than_or_equal_to = (student_marks <= maximum_marks)

print(f"Are the marks equal to passing marks? {marks_equal_to}")
print(f"Are the marks greater than passing marks? {marks_greater_than}")
print(f"Are the marks less than passing marks? {marks_less_than}")
print(f"Are the marks less than or equal to maximum marks? {marks_less_than_or_equal_to}")
print(f"=================================================================================")

# Task 21 – Online Shopping Eligibility
# An online shopping website offers free delivery when the order amount is ₹999 or more.
# Calculate:
# 1. Equal to (==)
# 2. Greater than (>)
# 3. Less than (<)
# 4. Greater than or equal to (>=)
# 5. Not equal to (!=)

order_amount = 1200
free_delivery_limit = 999

amount_equal_to = order_amount == free_delivery_limit
amount_greater_than = order_amount > free_delivery_limit
amount_less_than = order_amount < free_delivery_limit
amount_greater_or_equal_to = order_amount >= free_delivery_limit
amount_not_equal_to = order_amount != free_delivery_limit

print(f"Order amount equal to limit: {amount_equal_to}")
print(f"Order amount greater than limit:{amount_greater_than}")
print(f"Order amount less than limit: {amount_less_than}")
print(f"Eligible by amount comparison:{amount_greater_or_equal_to}")
print(f"Order amount not equal to limit:{amount_not_equal_to}")
print(f"=================================================================================")

# Task 22: Boundary Value Testing
# Scenario: A company provides a bonus to employees whose performance score is 80 or higher.
# Calculate:
# 1. Is the performance score equal to the eligibility score?
# 2. Is the performance score greater than the eligibility score?
# 3. Is the performance score greater than or equal to the eligibility score?
# 4. Is the performance score less than the eligibility score?
# 5. Is the performance score not equal to the eligibility score?

performance_score = 80
bonus_eligibility_score = 80

performance_equal_to = performance_score == bonus_eligibility_score
performance_greater_than = performance_score > bonus_eligibility_score
performance_greater_than_or_equal_to = performance_score >= bonus_eligibility_score
performance_less_than = performance_score < bonus_eligibility_score
performance_not_equal_to = performance_score != bonus_eligibility_score

print(f"1. Is the performance score equal to the eligibility score? {performance_equal_to}")
print(f"2. Is the performance score greater than the eligibility score? {performance_greater_than}")
print(f"3. Is the performance score greater than or equal to the eligibility score? {performance_greater_than_or_equal_to}")
print(f"4. Is the performance score less than the eligibility score? {performance_less_than}")
print(f"5. Is the performance score not equal to the eligibility score? {performance_not_equal_to}")
print(f"=================================================================================")

# Task 23 – Age Restriction System
# Real-world scenario: A website allows users between 18 and 60 years old to register.
# Calculate the following:
# 1. Is the user's age greater than or equal to the minimum age?
# 2. Is the user's age less than or equal to the maximum age?
# 3. Is the user's age equal to the minimum age?
# 4. Is the user's age equal to the maximum age?
# 5. Is the user's age less than the minimum age?
# 6. Is the user's age greater than the maximum age?

user_age = 24
min_age = 18
max_age = 60

user_age_greater_than_or_equal = user_age >= min_age
user_age_less_than_or_equal = user_age <= max_age
user_age_equal_to_min_age = user_age == min_age
user_age_equal_to_max_age = user_age == max_age
user_age_less_than = user_age < min_age
user_age_greater_than = user_age > max_age

print(f"1. Is the user's age greater than or equal to the minimum age? {user_age_greater_than_or_equal}")
print(f"2. Is the user's age less than or equal to the maximum age? {user_age_less_than_or_equal}")
print(f"3. Is the user's age equal to the minimum age? {user_age_equal_to_min_age}")
print(f"4. Is the user's age equal to the maximum age? {user_age_equal_to_max_age}")
print(f"5. Is the user's age less than the minimum age? {user_age_less_than}")
print(f"6. Is the user's age greater than the maximum age? {user_age_greater_than}")
print(f"=================================================================================")

# Task 24 – Employee Salary Verification
# Scenario: A company has defined a salary range for a particular job role.
# - Minimum salary: ₹20,000
# - Maximum salary: ₹50,000
# - Employee salary: ₹35,000
# Your task: Calculate these six comparisons:
# 1. Employee salary is greater than minimum salary.
# 2. Employee salary is less than maximum salary.
# 3. Employee salary is equal to minimum salary.
# 4. Employee salary is equal to maximum salary.
# 5. Employee salary is less than or equal to maximum salary.
# 6. Employee salary is greater than or equal to minimum salary.

min_salary = 20000
max_salary = 50000
emp_salary = 35000

emp_sal_greater_than = emp_salary > min_salary
emp_sal_less_than = emp_salary < max_salary
emp_sal_equal_to_min = emp_salary == min_salary
emp_sal_equal_to_max = emp_salary == max_salary
emp_sal_less_than_or_equal_to = emp_salary <= max_salary
emp_sal_greater_than_or_equal_to = emp_salary >= min_salary

print(f"1. Employee salary is greater than minimum salary. {emp_sal_greater_than}")
print(f"2. Employee salary is less than maximum salary. {emp_sal_less_than}")
print(f"3. Employee salary is equal to minimum salary. {emp_sal_equal_to_min}")
print(f"4. Employee salary is equal to maximum salary. {emp_sal_equal_to_max }")
print(f"5. Employee salary is less than or equal to maximum salary. {emp_sal_less_than_or_equal_to }")
print(f"6. Employee salary is greater than or equal to minimum salary. {emp_sal_greater_than_or_equal_to}")
print(f"=================================================================================")

# Task 25 – Product Stock Availability
# Scenario: An online store maintains a minimum and maximum stock level for a product.
# Calculate these six comparisons:
# 1. Product stock is greater than minimum stock.
# 2. Product stock is less than maximum stock.
# 3. Product stock is equal to minimum stock.
# 4. Product stock is equal to maximum stock.
# 5. Product stock is less than or equal to maximum stock.
# 6. Product stock is greater than or equal to minimum stock.

product_stock = 150
minimum_stock = 50
maximum_stock = 200

product_stock_greater_than_minimum_stock = product_stock > minimum_stock
product_stock_less_than_maximum_stock = product_stock < maximum_stock
product_stock_equal_to_minimum_stock = product_stock == minimum_stock
product_stock_equal_to_maximum_stock = product_stock == maximum_stock
product_stock_less_than_or_equal_to_maximum_stock  = product_stock <= maximum_stock
product_stock_greater_than_or_equal_to_minimum_stock = product_stock >= minimum_stock

print(f"1. Product stock is greater than minimum stock.: {product_stock_greater_than_minimum_stock}")
print(f"2. Product stock is less than maximum stock.: {product_stock_less_than_maximum_stock}")
print(f"3. Product stock is equal to minimum stock.: {product_stock_equal_to_minimum_stock}")
print(f"4. Product stock is equal to maximum stock.: {product_stock_equal_to_maximum_stock}")
print(f"5. Product stock is less than or equal to maximum stock.: {product_stock_less_than_or_equal_to_maximum_stock}")
print(f"6. Product stock is greater than or equal to minimum stock.: {product_stock_greater_than_or_equal_to_minimum_stock}")
print(f"=================================================================================")

# Task 26 – Online Exam Eligibility
# Scenario: An online examination platform has the following requirements:
# Write comparison expressions to check:
# 1. Is the student's age greater than or equal to the minimum age?
# 2. Are the student's marks greater than the passing marks?
# 3. Are the student's marks equal to the passing marks?
# 4. Is the exam fee equal to the required exam fee?
# 5. Is the exam fee different from the required exam fee?
# 6. Are the student's marks less than the passing marks?

student_age = 21
minimum_age = 18

student_marks = 65
passing_marks = 40

exam_fee_paid = 500
required_exam_fee = 500

age = student_age >= minimum_age
marks = student_marks > passing_marks
marks1 = student_marks == passing_marks
fees = exam_fee_paid == required_exam_fee
fees1 = exam_fee_paid != required_exam_fee
marks2 = student_marks < passing_marks

print(f"1. Is the student's age greater than or equal to the minimum age? {age}")
print(f"2. Are the student's marks greater than the passing marks? {marks}")
print(f"3. Are the student's marks equal to the passing marks? {marks1}")
print(f"4. Is the exam fee equal to the required exam fee? {fees}")
print(f"5. Is the exam fee different from the required exam fee? {fees1}")
print(f"6. Are the student's marks less than the passing marks? {marks2}")
