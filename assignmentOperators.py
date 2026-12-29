# Problem 1 – Employee Salary Management
# Imagine you are developing an employee salary management system.

# An employee has a basic salary of ₹25,000.

# The company makes the following changes:
# 1. Add ₹3,000 as a performance bonus.
# 2. Deduct ₹1,500 for a salary adjustment.
# 3. Increase the updated salary by 10%.
# Your task:

# Write Python code using assignment operators.

emp_salary = 25000
print(f"Salary: {emp_salary}")

performance_bonus = 3000
salary_adjustments = 1500
salary_increment = 10

emp_salary += performance_bonus
print(f"Salary after adding 3000 bonus:{emp_salary}")

emp_salary -= salary_adjustments
print(f"Salary after deducting 1500 adjustment: {emp_salary}")

emp_salary *= 1 + (salary_increment / 100)
print(f"Salary after 10% increment: {emp_salary}")
print("================================================================================================")

# Problem 2: Bank Account Management
# Now let's increase the difficulty slightly.

# Imagine you are developing a bank account management system.
# Perform these transactions:
# 1. Deposit ₹10,000.
# 2. Withdraw ₹5,000.
# 3. Add 5% interest to the updated balance.
# 4. Deduct ₹500 as a maintenance charge.

account_balance = 50000
print(f"Account Balance: {account_balance}")

deposit = 10000
withdraw = 5000
interest = 5
maintenance_charge = 500

account_balance += deposit
print(f"Balance after deposit 10000: {account_balance}")
account_balance -= withdraw
print(f"Balance after withdraw 5000: {account_balance}")
account_balance *= 1 + (interest / 100)
print(f"Balance after adding 5% interest: {account_balance}")
account_balance -= maintenance_charge
print(f"Balance after deducting maintenance charge: {account_balance}")
print("================================================================================================")

# Problem 3: Electricity Bill Management

# Imagine you are developing an electricity billing system.
# Perform these operations:
# 1. Add a late payment charge of ₹200 using.
# 2. Apply a 10% discount using.
# 3. Add a fixed service charge of ₹150 using.
# 4. Deduct ₹100 as a subsidy using.
# Your task: Write the complete Python code and print the bill after every operation.

electricity_bill = 2500
print(f"Electricity Bill: {electricity_bill}")

late_payment_charge = 200
bill_discount = 10
fixed_service_charge = 150
subsidy = 100

electricity_bill += late_payment_charge
print(f"Electricity bill after adding charges 200 for late payment: {electricity_bill}")

electricity_bill *= 1 - (bill_discount / 100)
print(f"Electricity bill after 10% discount: {electricity_bill}")

electricity_bill += fixed_service_charge
print(f"Electricity bill after adding 150 for service charges: {electricity_bill}")

electricity_bill -= subsidy
print(f"Electricity bill after deducting 100 for subsidy: {electricity_bill}")

print("================================================================================================")

# Task 39 – Problem 4: Shopping Cart Management
# Imagine you're developing an online shopping cart.
# Perform these operations:
# 1. Add ₹1,200 for another product using.
# 2. Apply a 15% discount using.
# 3. Add ₹100 delivery charges using.
# 4. Apply an additional ₹200 coupon discount using.
# 5. Calculate 18% GST on the updated amount and add it using.

cart_total = 5000
print(f"Amount in cart: {cart_total}")

product = 1200
cart_discount = 15
delivery_charges = 100
coupon_discount = 200
gst = 18

cart_total += product
print(f"Amount after adding 1200 for another product: {cart_total}")

cart_total *= 1 - (cart_discount / 100)
print(f"Amount after 15% discount: {cart_total}")

cart_total += delivery_charges
print(f"Amount after adding Rs.100 for delivery charges: {cart_total}")

cart_total -= coupon_discount
print(f"Amount after coupon discount: {cart_total}")

cart_total *= 1 + (gst / 100)
print(f"Amount after adding 18% GST: {cart_total}")
print("================================================================================================")


# Problem 5: Employee Attendance and Leave Management
# Imagine an employee has 20 available leave days.
# Perform the following operations:
# 1. Employee takes 3 leave days. 
# 2. Company grants 5 additional leave days. 
# 3. Employee takes 2 more leave days. 
# 4. Company doubles the available leave balance as part of a special leave benefit. 
# 5. Employee takes 4 leave days. 

total_available_leaves = 20

total_available_leaves -= 3
total_available_leaves += 5
total_available_leaves -= 2
total_available_leaves *= 2
total_available_leaves -= 4

print(f"Total Available Leaves: {total_available_leaves}")
print("================================================================================================")

# Problem 6: Stock Inventory Management
# Perform these operations:
# 1. Receive 200 new products.
# 2. Sell 150 products.
# 3. Double the inventory due to a new shipment.
# 4. Divide the available stock into 5 equal storage sections. 
# 5. Remove 20 damaged products.

available_stock = 500

available_stock += 200
available_stock -= 150
available_stock *= 2
available_stock //= 5
available_stock -= 20

print(f"Available Stock: {available_stock}")
print("================================================================================================")

# Problem 7: Production Packaging Management
# Imagine a factory has manufactured 1,000 products.
# Perform these operations:
# 1. Divide the total products into 4 equal batches.
# 2. Find the remaining products after dividing the batch quantity into groups of 30.

total_products = 1000

total_products /= 4
total_products %= 30

print((f"Remaining products: {total_products}"))
print("================================================================================================")

# Problem 8: Power and Exponent Management
# Imagine a company is calculating the growth of an investment.
# Initial investment:
# Perform these operations:
# 1. Calculate the square of the investment. 
# 2. Divide the updated value by 1000.
# 3. Calculate the square root of the updated value with 0.5.
investment = 1000

investment **= 2
investment /= 1000
investment **= 0.5

print(f"Investment: {investment}")
print("================================================================================================")