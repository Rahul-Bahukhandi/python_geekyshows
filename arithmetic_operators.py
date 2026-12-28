# Operators
# Arithmetic Operator
# '''a = int(input("Enter First number: "))
# b = int(input("Enter Second number: "))

# print("Addition: ",a + b)
# print("Subtraction: ",a - b)
# print("Multiplition: ",a * b)
# print("Exponent: ",a ** b)
# print("Division: ",a / b)
# print("Floor Division: ",a // b)
# print("Modulus: ",a + b)'''

# Level: 1 - Beginner
# Task 1: Shopping Bill Calculator.
# You purchase:
# - 2 shirts, each costing ₹500.
# - 1 pair of shoes costing ₹1,200.
# - 3 pairs of socks, each costing ₹100.
# Calculate:
# 1. Total cost of shirts.
# 2. Total cost of socks.
# 3. Grand total.
# Operators: *, +
shirt = 500
shoes = 1200
socks = 100

total_shirt = 2 * shirt
total_socks = 3 * socks
grand_total = total_shirt + total_socks + shoes

print("Total cost of shirts: ", total_shirt)
print("Total cost of socks: ", total_socks)
print("Grand Total: ", grand_total)
print("===============================================================")

# Task: 2 - Monthly Salary Calculator
# An employee earn Rs.25000 per month and recievs a monthly increment of Rs.3000.
# Calculate:
# 1. Annual salary before increment.
# 2. New monthly salary.
# 3. Annual salary after increment.

months = 12
monthly_salary = 25000
increment = 3000

annual_salary_before_increment = monthly_salary * months
new_monthly_salary = monthly_salary + increment
annual_salary_after_increment = new_monthly_salary * months

print("Annual salary before increment: ", annual_salary_before_increment)
print("New monthly salary: ", new_monthly_salary)
print("Annual salary after increment: ", annual_salary_after_increment)
print("===============================================================")

# Task 3: Resturant Bill Spliting
# Four friends visit a restaurant.
# Restaurant bill = Rs. 2400
# Total Friends =  4

bill = 2400
friends = 4

bill_spliting = bill // friends

print("Amount of each friend must pay: Rs.",bill_spliting)
print("===============================================================")

# Task 4: Electricity Bill Calculator.
# An electricity connection consumes 250 units.
# Electricity Rates:
#   i). First 100 units: Rs. 3 per unit.
#   ii). Remaining units: Rs. 5 per unit.
# Calculate:
#   1. Cost of the first 100 units.
#   2. Cost of the remaining 150 units.
#   3. Total Electricity Bill.
total_units = 250
units = 100
other_units = total_units - units

first_units = 3
remaining_units = 5

cost_first_units = units * first_units
cost_remaining_units = other_units * remaining_units
total_electricity_bill = cost_first_units + cost_remaining_units

print("Cost of the first 100 units: Rs.",cost_first_units)
print("Cost of the remaining units: Rs.",cost_remaining_units)
print("Total Electricity Bill: Rs.",total_electricity_bill)
print("===============================================================")

# Task 5: Discount Calculator
# A mobile phone costs Rs. 20000, and the shop offers 15% discounts.
# Write a python program to calculate:
#   i) Discount amount
#   ii) Final price after discount.

mobile_price = 20000
discount = 15

discount_amount = mobile_price * discount / 100
final_price = mobile_price - discount_amount

print("Mobile price before discount: Rs.",mobile_price)
print("Discount amount: Rs.",discount_amount)
print("Mobile price after discount: RS.",final_price)
print("===============================================================")

# Task 6: ATM Cash WIthdrawal
# A customer has Rs. 10000 in their bank account and withdraws Rs. 2,750.
# Calculate:
#   i) Remaining bank balance.
#   ii) Number of Rs. 500 notes required.
#   iii) Remaining amount differ issuing Rs. 500 notes.

bank_balance = 10000
withdraws = 2750
note_required = 500

remaining_balance = bank_balance - withdraws
no_of_notes_required = withdraws // note_required
remaining_amount = withdraws % note_required 

print("Remaining bank balance: Rs.",remaining_balance)
print("Number of Rs. 500 notes required: ",no_of_notes_required)
print("Remaining amount differ issuing Rs. 500 notes: ",remaining_amount)
print("===============================================================")

# Task 7: Time Conversion
# Suppose you're developing a movie ticket booking application.
# A movie has a total duration of 185 minutes.
# Write a Python program tp convert this duration into:
#   i> Complete hours.
#   ii> Remaining minutes.

total_minutes = 185
one_hr = 60

complete_hrs = total_minutes // one_hr
remaining_mins = total_minutes % one_hr

print("Complete Hours: ",complete_hrs)
print("Remaining minutes: ",remaining_mins)
print("===============================================================")

# Task 8: Employee Working Hours
# An employee works:
# - 8 hours per day.
# - 22 working days per month.
# Calculate:
# 1. Total monthly working hours.
# 2. Total working minutes.
# 3. Total working seconds.

hours_per_day = 8
working_days_per_month = 22
minutes_per_hour = 60
seconds_per_minute = 60

total_monthly_working_hrs = working_days_per_month * hours_per_day 
total_working_minutes = total_monthly_working_hrs * minutes_per_hour
total_working_seconds = total_working_minutes * seconds_per_minute

print("Total monthly working hours: ", total_monthly_working_hrs)
print("Total working minutes: ",total_working_minutes)
print("Total working seconds: ",total_working_seconds)
print("===============================================================")

# Task 9: Fuel Cost Calculator.
# A car travels 450 km.
# Total Disance = 450km
# Mileage = 15km/litre
# Petrol_Price = Rs. 95/litre
# Calculate:
#       i. Total petrol required
#       ii. Total petrol cost

total_distance = 450
mileage = 15
petrol_price = 95

total_petrol = total_distance / 15
total_petrol_cost = total_petrol * petrol_price

print("Total petrol required: ",total_petrol)
print("Total petrol cost: ",total_petrol_cost)
print("===============================================================")

# Task 10: Online Shopping Delivery
# A customer purchases a product online.
# - Product price = ₹1,500
# - Delivery charge = ₹80
# - Coupon discount = ₹200
# Calculate:
# 1. Total price before discount.
# 2. Final payable amount after discount. 

product_price = 1500
delivery_charge = 80
coupon_discount = 200

total_price_before_discount = product_price + delivery_charge
final_price_after_discount = total_price_before_discount - coupon_discount 

print(f"Total price before discount:{total_price_before_discount}")
print(f"Total paable amount after discount:{final_price_after_discount}")
print("===============================================================")

# Task 11: Currency Notes Calculator
# A customer wants to withdraw Rs. 4850 from an ATM.
# Available denominations:
# .500 .200 .100 .50
# Calculate how many notes of each denomination are required.

amount = 4850

note_1 = 500
note_2 = 200
note_3 = 100
note_4 = 50

note_500 = amount // note_1
note_500_rem = amount % note_1

note_200 = note_500_rem // note_2
note_200_rem = note_500_rem % note_2

note_100 = note_200_rem // note_3
note_100_rem = note_200_rem % note_3

note_50 = note_100_rem // note_4
note_50_rem = note_100_rem % note_4

print(f"Denomination:{note_1}, Number of notes:{note_500}")
print(f"Denomination:{note_2}, Number of notes:{note_200}")
print(f"Denomination:{note_3}, Number of notes:{note_100}")
print(f"Denomination:{note_4}, Number of notes:{note_50}")
print("===============================================================")

# Task 12: Age Calculator
# An employee is 24 years old.
# Write a Python program to calculate:
# 1. Age in months.
# 2. Age in weeks (assume 52 weeks per year).
# 3. Age in days (assume 365 days per year).

emp_age_years = 24.5
months_per_year = 12
weeks_per_year = 52
days_per_year = 365

age_in_months = emp_age_years * months_per_year
age_in_weeks = emp_age_years * weeks_per_year
age_in_days = emp_age_years * days_per_year

print("Age in months: ", age_in_months)
print("Age in weeks: ", age_in_weeks)
print("Age in days: ", age_in_days)
print("===============================================================")

# Task 13: Warehouse Inventory
# Difficulty: Medium
# A warehouse has the following inventory:
# - Initial products = 1,250
# - Products sold = 175
# - Damaged products = 85
# - Newly arrived products = 200
# Calculate:
# 1. Remaining products after sales.
# 2. Remaining products after removing damaged products.
# 3. Final inventory after receiving new products.
# Conditions:
# - Use separate variables for each calculation.
# - Don't hardcode values inside calculations.
# - Print all three results.

# Task 13: Warehouse Inventory
# Difficulty: Medium
# A warehouse has the following inventory:
# - Initial products = 1,250
# - Products sold = 175
# - Damaged products = 85
# - Newly arrived products = 200
# Calculate:
# 1. Remaining products after sales.
# 2. Remaining products after removing damaged products.
# 3. Final inventory after receiving new products.

initial_products = 1250
products_sold = 175
damaged_products = 85
newly_arrived_products = 200

remaining_products_after_sales = initial_products - products_sold
remaining_products_after_removing_damaged_products = remaining_products_after_sales - damaged_products
final_Inventory = remaining_products_after_removing_damaged_products + newly_arrived_products

print(f"Remaining products after sales:{remaining_products_after_sales}")
print(f"Remaining products after removing damaged products:{remaining_products_after_removing_damaged_products}")
print(f"Final inventory after receiving new products:{final_Inventory}")
print("===============================================================")

# Task 14
# Topic: Percentage Calculation – Employee Salary Management

# Difficulty: Intermediate

# Real-world scenario
# A company offers an employee a monthly basic salary of ₹30,000.

# The company provides:
# - HRA (House Rent Allowance): 20% of basic salary.
# - DA (Dearness Allowance): 10% of basic salary.
# - PF (Provident Fund deduction): 12% of basic salary.
# - Professional Tax: ₹200 fixed.
# Your task is to calculate the employee's final monthly salary.
# Your requirements
# Write a Python program to calculate:
# 1. HRA amount.
# 2. DA amount.
# 3. PF deduction.
# 4. Gross salary (Basic Salary + HRA + DA).
# 5. Total deductions (PF + Professional Tax).
# 6. Final take-home salary (Gross Salary − Total Deductions).


basic_salary = 30000
hra_percentage = 20
da_percentage = 10
pf_percentage = 12
professional_tax = 200

hra_amount = basic_salary * hra_percentage / 100
da_amount = basic_salary * da_percentage / 100
pf_deduction = basic_salary * pf_percentage / 100

gross_salary = basic_salary + hra_amount + da_amount
total_deductions = pf_deduction + professional_tax
final_salary = gross_salary - total_deductions

print(f"1. Basic Salary: Rs.{basic_salary}")
print(f"2. HRA Amount: Rs.{hra_amount}")
print(f"3. DA Amount: Rs.{da_amount}")
print(f"4. PF Deduction: Rs.{pf_deduction}")
print(f"5. Gross Salary: Rs.{gross_salary}")
print(f"6. Total Deductions: Rs.{total_deductions}")
print(f"7. Final Take-Home Salary: Rs.{final_salary}")
print("===============================================================")

# Task 15 – Shopping Discount + GST + Final Billing

# You purchase a laptop from a store.
# - Laptop price: ₹50,000
# - Discount: 10%
# - GST: 18% (calculated on the discounted price)
# Your task: Write a Python program to calculate:
# 1. Discount amount.
# 2. Price after discount.
# 3. GST amount.
# 4. Final bill amount.

laptop_price = 50000
discount = 10 
gst = 18

discount_amount = laptop_price * discount / 100
discounted_price = laptop_price - discount_amount
gst_amount = discounted_price * gst / 100
price_after_gst = discounted_price + gst_amount

print(f"Original Price:{laptop_price}")
print(f"Discount Amount:{discount_amount}")
print(f"Price After Discount:{discounted_price}")
print(f"GST Amount:{gst_amount}")
print(f"Final Price:{price_after_gst}")
print(f"==================================================================")

# Task 16 – Electricity Bill Calculator
# Scenario: An electricity company charges customers based on units consumed.
# Electricity units	Rate per unit
# First 100 units	₹3
# Next 100 units (101–200)	₹5
# Above 200 units	₹8
# Suppose a customer consumes 250 units.
# Your task
# Calculate:
# 1. Cost of first 100 units.
# 2. Cost of next 100 units.
# 3. Cost of remaining 50 units.
# 4. Total electricity bill.

total_units = 250
first_100_units = 3
next_100_units = 5
above_200_units = 8

cost_of_first_100_units = 100 * first_100_units
cost_of_next_100_units = 100 * next_100_units
cost_of_remaining_50_units = (total_units - 200) * above_200_units
total_electricity_bill = (
    cost_of_first_100_units + cost_of_next_100_units + cost_of_remaining_50_units
)

print(f"Total Units Consumed:{total_units}")
print(f"Cost Of First 100 Units:{cost_of_first_100_units}")
print(f"Cost Of Next 100 Units:{cost_of_next_100_units}")
print(f"Cost Of Remaining 50 Units:{cost_of_remaining_50_units}")
print(f"Total Electricity Bill:{total_electricity_bill}")
print(f"===============================================================")