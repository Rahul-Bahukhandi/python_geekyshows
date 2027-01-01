# Task 1: Employee Salary Conversion
# Scenario: An HR application receives salary information in string format.
# Your tasks:
# 1. Convert employee_salary into an integer.
# 2. Calculate a 10% bonus.
# 3. Calculate total salary.
# 4. Print the data type of all three variables.

# employee_salary = "35000"
# employee_bonus = 10

# employee_salary = int(employee_salary)
# bonus_amount = employee_salary * employee_bonus / 100
# total_Salary = employee_salary + bonus_amount

# print(f"Total Salary: {total_Salary}")
# print("==========================================================================")

# Task 2: E-commerce Billing
# Scenario: A customer purchases three products.
# Your tasks:
# 1. Convert price into float.
# 2. Convert quantity into integer.
# 3. Calculate total amount.
# 4. Print the final amount and its data type.
product_price = "799.50"
product_quantity = "3"

product_price = float(product_price)
product_quantity = int(product_quantity)

total_amount = product_price * product_quantity
print(f"1. Final amount: {total_amount}. \n2. Data-Type: {type(total_amount)}")
print("==========================================================================")

# Task 3: Employee Attendance
# Scenario: An attendance system receives attendance information.
# Your tasks:
# 1. Calculate the attendance eligibility using a comparison.
# 2. Convert the result into a boolean explicitly using bool().
# 3. Print the result and its data type.

employee_attendance = 95
minimum_attendance = 75

attendance_eligibility = employee_attendance >= minimum_attendance
attendance_eligibility = bool(attendance_eligibility)

print(f"1. Result: {attendance_eligibility}. \n2. Data-Type: {type(attendance_eligibility)}")
print("==========================================================================")

# Task 4: Customer Registration
# Scenario: A registration system receives customer information.
# Your tasks:
# 1. Convert age into integer.
# 2. Convert salary into float.
# 3. Convert age into string again.
# 4. Print the values and their data types.

# customer_name = "Rahul"
# customer_age = "24"
# customer_salary = "30000.50"

# customer_age = int(customer_age)
# customer_salary = float(customer_salary)
# customer_age = str(customer_age)

# print(f"1. Customer Name: {customer_name}. \n(i) Data-Type: {type(customer_name)} \n2. Customer Age: {customer_age}. \n(ii) Data-Type: {type(customer_age)} \n3. Customer Salary: {customer_salary} \n(iii) Data-Type: {type(customer_salary)}")
# print("==========================================================================")

# Task 5: Shopping Cart Conversion
# Scenario: An e-commerce application receives product IDs as a string.
# Your tasks:
# 1. Convert the string into a list using split(",").
# 2. Convert every product ID into an integer.
# 3. Print the final list.
# 4. Print the data type of the list and its first element.

product_ids = "101,102,103,104"

product_ID = product_ids.split(",")
product_ID = [int(product_id) for product_id in product_ID]

print(f"1. Final List: {product_ID}. \n2. List Data-Type: {type(product_ID)}. \n3. First Element Data-Type: {type(product_ID[0])}")
print("==========================================================================")

# Task 6: Employee Performance Conversion
# Scenario: An HR application receives employee performance scores in string format.
# Your tasks:
# 1. Convert all three performance scores into integers.
# 2. Calculate the average performance score.
# 3. Convert the average score into an integer.
# 4. Print the average score and its data type.

employee_score_1 = "85"
employee_score_2 = "90"
employee_score_3 = "78"

employee_score_1 = int(employee_score_1)
employee_score_2 = int(employee_score_2)
employee_score_3 = int(employee_score_3)

average_score = (employee_score_1 + employee_score_2 + employee_score_3) / 3
average_score = int(average_score)

print(f"1. Average Score: {average_score} \n2. Data-Type: {type(average_score)}")
print("==========================================================================")

# Task 7: Product Price Conversion
# Scenario: An e-commerce application receives product prices as strings.
# Your tasks:
# 1. Convert all three prices into floats.
# 2. Calculate the total price.
# 3. Calculate 18% GST on the total price.
# 4. Calculate the final amount (total price + GST).
# 5. Print the final amount and its data type.

product_price_1 = "499.99"
product_price_2 = "299.50"
product_price_3 = "199.75"
gst = 18

product_price_1 = float(product_price_1)
product_price_2 = float(product_price_2)
product_price_3 = float(product_price_3)

total_price = product_price_1 + product_price_2 + product_price_3
gst_price = total_price * 18 / 100
final_price = total_price + gst_price

print(f"1. Final amount: {final_price}. \n2. Data-Type: {type(final_price)}")
print("==========================================================================")

# Task 8: Bank Account Balance Conversion
# Scenario: A banking application receives account balance and transaction amounts as strings.

account_balance = "25000.50"
deposit_amount = "5000"
withdrawal_amount = "2500.75"

# Your tasks:
# 1. Convert account balance into a float.
# 2. Convert deposit amount into an integer.
# 3. Convert withdrawal amount into a float.
# 4. Calculate the updated account balance after deposit and withdrawal.
# 5. Print the updated balance and its data type.

account_balance = float(account_balance)
deposit_amount = int(deposit_amount)
withdrawal_amount = float(withdrawal_amount)

updated_account_balance = account_balance + deposit_amount - withdrawal_amount
print(f"1. Updated Balance: {updated_account_balance}. \n2. Data-Type: {type(updated_account_balance)}")
print("==========================================================================")

# Task 9: Customer Age and Eligibility Conversion
# Scenario: An online insurance application receives customer information as strings.

customer_age = "24"
minimum_age = "18"
maximum_age = "60"

# Your tasks:
# 1. Convert all three values into integers.
# 2. Check whether the customer is eligible (age must be greater than or equal to minimum age).
# 3. Check whether the customer is within the allowed age range (minimum age to maximum age).
# 4. Store both comparison results in separate variables.
# 5. Print both results and their data types.

customer_age = int(customer_age)
minimum_age = int(minimum_age)
maximum_age = int(maximum_age)

customer_eligibility = (customer_age >= minimum_age) and (customer_age <= maximum_age)
customer_allowed = (customer_age >= minimum_age) and (customer_age <= maximum_age)

print(f"1. Customer Eligibility: {customer_eligibility}. \n a. Data-Type: {type(customer_eligibility)}. \n 2. Customer Allowed: {customer_allowed}. \n b. Data-Type: {type(customer_allowed)}")
print("==========================================================================")

# Task 10: Employee Salary Eligibility
# Scenario: A company receives employee salary information in string format. HR wants to check whether an employee qualifies for a salary benefit.

employee_salary = "35000"
minimum_salary = "25000"
maximum_salary = "50000"

# Your tasks:
# 1. Convert all three variables into integers.
# 2. Check whether the employee's salary is greater than or equal to the minimum salary.
# 3. Check whether the employee's salary is less than or equal to the maximum salary.
# 4. Store both results in separate Boolean variables.
# 5. Create a third variable that checks whether both conditions are True using and.
# 6. Print all three results and their data types.

employee_salary = int(employee_salary)
minimum_salary = int(minimum_salary)
maximum_salary = int(maximum_salary)

is_salary_above_minimum = employee_salary >= minimum_salary
is_salary_below_maximum = employee_salary <= maximum_salary

is_employee_eligible = is_salary_above_minimum and is_salary_below_maximum

print(f"1. {is_salary_above_minimum}. \na.{type(is_salary_above_minimum)} \n2. {is_salary_below_maximum}. \n{type(is_salary_below_maximum)} \n3. {is_employee_eligible}. \nb.{type(is_employee_eligible)}")
print("==========================================================================")

# Task 11: Online Shopping Discount Conversion
# Scenario: An e-commerce application receives product price and discount percentage as strings.
product_price = "5000.50"
discount_percentage = "15"
# Your tasks:
# 1. Convert product_price into a float.
# 2. Convert discount_percentage into an integer.
# 3. Calculate the discount amount.
# 4. Calculate the final price after applying the discount.
# 5. Convert the final price into an integer.
# 6. Print the final price and its data type.

product_price = float(product_price)
discount_percentage = int(discount_percentage)

discount_amount = product_price * discount_percentage / 100
final_amount = product_price - discount_amount
final_amount = int(final_amount)
print(f"1. Final Price: {final_amount}. \n2. Data-Type: {type(final_amount)}")
print("==========================================================================")

# Task 12: Employee Bonus and Salary Conversion.
# Scenario: An HR application receives employee salary and bonus percentage as strings.
employee_salary = "45000.75"
bonus_percentage = "12.5"
# Your tasks:
# 1. Convert employee salary into a float.
# 2. Convert bonus percentage into a float.
# 3. Calculate the bonus amount.
# 4. Calculate the total salary after adding the bonus.
# 5. Convert the total salary into an integer.
# 6. Print the final salary and its data type.

employee_salary = float(employee_salary)
bonus_percentage = float(bonus_percentage)
bonus_amount = employee_salary * bonus_percentage / 100
total_salary = employee_salary - bonus_amount
total_salary = int(total_salary)
print(f"Total Salary: {total_salary}. \nData_Type: {type(total_salary)}")
print("==========================================================================")


# Task 13: Product Inventory Conversion
# Scenario: An inventory management system receives product stock information as strings.
total_stock = "500"
sold_stock = "125"
damaged_stock = "15"
# Your tasks:
# 1. Convert all three variables into integers.
# 2. Calculate remaining stock after sales.
# 3. Calculate available stock after excluding damaged products.
# 4. Convert available stock into a string.
# 5. Print available stock and its data type.

total_stock = int(total_stock)
sold_stock = int(sold_stock)
damaged_stock = int(damaged_stock)

remaining_stock = total_stock - sold_stock
available_stock = remaining_stock - damaged_stock
available_stock = str(available_stock)

print(f"1. Available Stock: {available_stock}. \n(A). Data-Type: {type(available_stock)}")
print("==========================================================================")

# Task 14: Employee Monthly Salary Report
# Scenario: An HR application receives employee salary details in string format.
basic_salary = "25000"
hra_percentage = "20"
da_percentage = "10"
# Your tasks:
# 1. Convert all three variables into integers.
# 2. Calculate HRA (20% of basic salary).
# 3. Calculate DA (10% of basic salary).
# 4. Calculate gross salary (basic salary + HRA + DA).
# 5. Convert gross salary into a float.
# 6. Print gross salary and its data type.

basic_salary = int(basic_salary)
hra_percentage = int(hra_percentage)
da_percentage = int(da_percentage)

hra_amount = basic_salary * hra_percentage / 100
da_amount = basic_salary * da_percentage / 100

gross_salary = basic_salary + hra_amount + da_amount
gross_salary = float(gross_salary)

print(f"1. Gross Salary: {gross_salary}. \n(A). Data-Type: {type(gross_salary)}")
print("==========================================================================")

# Task 15: E-commerce Order Summary
# Scenario: An e-commerce application receives order information as strings.

product_price = "1499.99"
product_quantity = "3"
delivery_charge = "50.50"
discount_percentage = "10"

# Your tasks:
# 1. Convert product price into a float.
# 2. Convert product quantity into an integer.
# 3. Convert delivery charge into a float.
# 4. Convert discount percentage into an integer.
# 5. Calculate the subtotal (product price × quantity).
# 6. Calculate the discount amount (10% of subtotal).
# 7. Calculate the final payable amount (subtotal − discount + delivery charge).
# 8. Convert the final payable amount into an integer.
# 9. Print the final payable amount and its data type.

product_price = float(product_price)
product_quantity = int(product_quantity)
delivery_charge = float(delivery_charge)
discount_percentage = int(discount_percentage)

subtotal = product_price * product_quantity
discount_amount = subtotal * discount_percentage / 100
final_payable_amount = subtotal - discount_amount + delivery_charge
final_payable_amount = int(final_payable_amount)

print(f"1. Final Payable Amount: {final_payable_amount}. \n(A). Data-Type: {type(final_payable_amount)}")
print("==========================================================================")


# Task 16: Employee Annual Salary Conversion

# Scenario: An HR application receives an employee's monthly salary in string format.
# Your tasks:
# 1. Convert monthly_salary into an integer.
# 2. Calculate the annual salary.
# 3. Calculate a 15% annual bonus.
# 4. Calculate the total annual compensation (annual salary + bonus).
# 5. Print all calculated values with their data types.
# Given data:

monthly_salary = "30000"
bonus_percentage = "15"

# Expected concepts to practise:
# - Explicit type conversion (int())
# - Arithmetic operators (*, /, +)
# - Operator precedence
# - Data types (int, float)
monthly_salary = int(monthly_salary)
annual_salary = monthly_salary * 12
bonus_percentage = int(bonus_percentage)

bonus_amount = annual_salary * bonus_percentage / 100
total_compensation = annual_salary + bonus_amount

print(f"1. Annual Salary: {annual_salary}. \n(A). Data-Type: {type(annual_salary)}")
print(f"2. Bonus Amount: {bonus_amount}. \n(B). Data-Type: {type(bonus_amount)}")
print(f"3. Total Annual Compensation: {total_compensation}. \n(C). Data-Type: {type(total_compensation)}")
print("==========================================================================")

# Task 17: Shopping Cart – Multiple Product Billing
# Scenario: An e-commerce application receives product prices and quantities as strings.

# Given data:
product_1_price = "499.50"
product_1_quantity = "2"

product_2_price = "299.99"
product_2_quantity = "3"

delivery_charge = "60"

# Your tasks:
# 1. Convert both product prices into floats.
# 2. Convert both quantities into integers.
# 3. Convert delivery charge into a float.
# 4. Calculate the total amount for each product.
# 5. Calculate the subtotal of both products.
# 6. Calculate the final payable amount after adding delivery charge.
# 7. Convert the final payable amount into an integer.
# 8. Print calculated values along with their data types.

product_1_price = float(product_1_price)
product_1_quantity = int(product_1_quantity)

product_2_price = float(product_2_price)
product_2_quantity = int(product_2_quantity)

delivery_charge = float(delivery_charge)

total_product_1 = product_1_price * product_1_quantity
total_product_2 = product_2_price * product_2_quantity
subtotal = total_product_1 + total_product_2

final_payable_amount = subtotal + delivery_charge
final_payable_amount = int(final_payable_amount)

print(f"1. Total Product 1: {total_product_1}. \n(A). Data-Type: {type(total_product_1)}")
print(f"2. Total Product 2: {total_product_2}. \n(B). Data-Type: {type(total_product_2)}")
print(f"3. Subtotal: {subtotal}. \n(C). Data-Type: {type(subtotal)}")
print(f"4. Final Payable Amount: {final_payable_amount}. \n(D). Data-Type: {type(final_payable_amount)}")   
print("==========================================================================")


# Task 18: Employee Salary Increment Calculator
# Scenario: An HR application receives employee salary and increment percentage in string format.

# Given data:
employee_salary = "35000"
increment_percentage = "12"

# Your tasks:
# 1. Convert employee_salary into an integer.
# 2. Convert increment_percentage into an integer.
# 3. Calculate the increment amount.
# 4. Calculate the new monthly salary after increment.
# 5. Calculate the new annual salary.
# 6. Convert the new annual salary into a string.
# 7. Print all calculated values along with their data types.

employee_salary = int(employee_salary)
increment_percentage = int(increment_percentage)

increment_amount = employee_salary * increment_percentage / 100
new_monthly_salary = employee_salary + increment_amount
new_annual_salary = new_monthly_salary * 12
new_annual_salary = str(new_annual_salary)

print(f"1. Monthly Salary: {employee_salary}. \n(A). Data-Type: {type(employee_salary)}")
print(f"2. Increment Amount: {increment_amount}. \n(B). Data-Type: {type(increment_amount)}")
print(f"3. New Monthly Salary: {new_monthly_salary}. \n(C). Data-Type: {type(new_monthly_salary)}")
print(f"4. New Annual Salary: {new_annual_salary}. \n(D). Data-Type: {type(new_annual_salary)}")        
print("==========================================================================")

# Task 19: Bank Account Transaction Calculator
# Scenario: A banking application receives account balance, deposit amount, and withdrawal amount in string format.

# Given data:
account_balance = "25000.50"
deposit_amount = "5000"
withdrawal_amount = "2500.75"

# Your tasks:
# 1. Convert account_balance into a float.
# 2. Convert deposit_amount into an integer.
# 3. Convert withdrawal_amount into a float.
# 4. Calculate the updated account balance after deposit and withdrawal.
# 5. Calculate a 5% interest on the updated balance.
# 6. Calculate the final account balance after adding interest.
# 7. Convert the final account balance into an integer.
# 8. Print all calculated values along with their data types.

account_balance = float(account_balance)
deposit_amount = int(deposit_amount)
withdrawal_amount = float(withdrawal_amount)

updated_account_balance = account_balance + deposit_amount - withdrawal_amount
interest_amount = updated_account_balance * 5 / 100     
final_account_balance = updated_account_balance + interest_amount
final_account_balance = int(final_account_balance)

print(f"1. Account Balance: {account_balance}. \n(A). Data-Type: {type(account_balance)}")
print(f"2. Interest Amount: {interest_amount}. \n(B). Data-Type: {type(interest_amount)}")
print(f"3. Final Account Balance: {final_account_balance}. \n(C). Data-Type: {type(final_account_balance)}")
print(f"1. Updated Account Balance: {updated_account_balance}. \n(A). Data-Type: {type(updated_account_balance)}")
print(f"2. Interest Amount: {interest_amount}. \n(B). Data-Type: {type(interest_amount)}")
print(f"3. Final Account Balance: {final_account_balance}. \n(C). Data-Type: {type(final_account_balance)}")
print("==========================================================================")

# Task 20: Employee Performance and Bonus Calculator
# Scenario: An HR application receives employee performance scores and monthly salary in string format.

# Given data:
employee_salary = "40000"

performance_score_1 = "85"
performance_score_2 = "90"
performance_score_3 = "95"

bonus_percentage = "10"

# Your tasks:
# 1. Convert employee salary into an integer.
# 2. Convert all three performance scores into integers.
# 3. Calculate the average performance score.
# 4. Convert the average performance score into an integer.
# 5. Calculate the employee bonus using the given bonus percentage.
# 6. Calculate the total salary after adding the bonus.
# 7. Convert the total salary into a string.
# 8. Print all calculated values along with their data types.
# Concepts to practise:
# - Explicit type conversion
# - Arithmetic operators
# - Operator precedence
# - Integer and float operations
# - Variable reassignment

employee_salary = int(employee_salary)
performance_score_1 = int(performance_score_1)
performance_score_2 = int(performance_score_2)
performance_score_3 = int(performance_score_3)
bonus_percentage = float(bonus_percentage)

average_performance_score = (performance_score_1 + performance_score_2 + performance_score_3) / 3
average_performance_score = int(average_performance_score)  

emp_bonus = employee_salary * bonus_percentage / 100
total_salary = employee_salary + emp_bonus
total_salary = str(total_salary)

print(f"1. Employee Salary: {employee_salary}. \n(A). Data-Type: {type(employee_salary)}")
print(f"2. Performance Score 1: {performance_score_1}. \n(B). Data-Type: {type(performance_score_1)}")
print(f"3. Performance Score 2: {performance_score_2}. \n(C). Data-Type: {type(performance_score_2)}")
print(f"4. Performance Score 3: {performance_score_3}. \n(D). Data-Type: {type(performance_score_3)}")
print(f"5. Average Performance Score: {average_performance_score}. \n(E). Data-Type: {type(average_performance_score)}")
print(f"6. Employee Bonus: {emp_bonus}. \n(F). Data-Type: {type(emp_bonus)}")
print(f"7. Total Salary: {total_salary}. \n(G). Data-Type: {type(total_salary)}")
print("==========================================================================")

# Task 21: E-commerce GST and Discount Calculator
# Scenario: An e-commerce application receives product price, quantity, discount percentage, and GST percentage in string format.

# Given data:
product_price = "1200.50"
product_quantity = "2"
discount_percentage = "10"
gst_percentage = "18"

# Your tasks:
# 1. Convert product price into a float.
# 2. Convert product quantity into an integer.
# 3. Convert discount percentage into an integer.
# 4. Convert GST percentage into an integer.
# 5. Calculate subtotal (product price × quantity).
# 6. Calculate discount amount.
# 7. Calculate amount after discount.
# 8. Calculate GST on the discounted amount.
# 9. Calculate final payable amount (amount after discount + GST).
# 10. Convert final payable amount into an integer.
# 11. Print all calculated values along with their data types.

product_price = float(product_price)
product_quantity = int(product_quantity)    
discount_percentage = int(discount_percentage)
gst_percentage = int(gst_percentage)

subtotal = product_price * product_quantity
discount_amount = subtotal * discount_percentage / 100  

amount_after_discount = subtotal - discount_amount
gst_amount = amount_after_discount * gst_percentage / 100

final_payable_amount = amount_after_discount + gst_amount
final_payable_amount = int(final_payable_amount)

print(f"1. Subtotal: {subtotal}. \n(A). Data-Type: {type(subtotal)}")
print(f"2. Discount Amount: {discount_amount}. \n(B). Data-Type: {type(discount_amount)}")  
print(f"3. Amount After Discount: {amount_after_discount}. \n(C). Data-Type: {type(amount_after_discount)}")
print(f"4. GST Amount: {gst_amount}. \n(D). Data-Type: {type(gst_amount)}")
print(f"5. Final Payable Amount: {final_payable_amount}. \n(E). Data-Type: {type(final_payable_amount)}")
print("==========================================================================")