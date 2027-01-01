# Real-World Examples.
# Example 1: Employee Salary System
# Scenario: HR receives salary information as a string but needs to calculate a bonus.

salary = "25000"

salary = int(salary)

bonus = salary * 10 / 100

total_salary = salary + bonus

print("Salary:", salary)
print("Bonus:", bonus)
print("Total Salary:", total_salary)
print("=======================================================")

# Example 2: E-commerce Billing System
# Scenario: A shopping application receives product price and quantity from user input.

product_price = "499"
quantity = "5"

product_price = float(product_price)
quantity = int(quantity)

total_amount = product_price * quantity
print(f"Total Amount: {total_amount}")
print("=======================================================")