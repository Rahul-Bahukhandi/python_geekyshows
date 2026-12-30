# Membership Operators in Python
# Task 1: Scenario: Online Shopping – Product Availability
# Write a Python program that:
# 1. Checks whether the customer's requested product exists.
# 2. If available, print "Product is available."
# 3. Otherwise, print "Product is not available."
# 4. Change customer_product to "Webcam" and check again.

available_products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

customer_product = "Webcam"

if customer_product not in available_products:
    print(f"Product is available!!")
else:
    print(f"Product is not available!!")
print("================================================================================")
# Task 2: Employee Access Management
# Real-world scenario:
# A company maintains a list of employees who are authorized to access its internal system.
# Write a Python program that:
# 1. Checks whether employee_name exists in authorized_employees using in.
# 2. If the employee exists, print "Employee is authorized."
# 3. Otherwise, print "Employee is not authorized."
# 4. Change employee_name to "Rohit".
# 5. Check whether "Rohit" is not in the authorized list using not in.
# 6. Print the appropriate message.

authorized_employees = ["Rahul", "Amit", "Priya", "Neha", "Vikas"]

employee_name = "Amit"
emp_name = "Rohit"

if employee_name in authorized_employees:
    print("Employee is authorized.")
else:
    print("Employee is not authorized.")
    
if emp_name not in authorized_employees:
    print("Employee is not in the above list.")
print("================================================================================")
# Task 3 – Online Banking: ATM Card Validation.
# Write a program that:
# 1. Checks whether customer_card exists in active_cards using in.
# 2. If available, print "ATM card is active."
# 3. Otherwise, print "ATM card is inactive or invalid."
# 4. Change customer_card to "99999".
# 5. Use not in to check whether the card is missing from the active card list.
# 6. Print an appropriate message.

active_cards = ["12345", "23456", "34567", "45678", "56789"]

customer_card = "34567"
customer_card1 = "99999"

if customer_card in active_cards:
    print(f"ATM card is active.")
else:
    print(f"ATM card is inactive or invalid.")
    
if customer_card1 not in active_cards:
    print("ATM card is not registered.")
print("================================================================================")
# Task 4 – Company Email Verification
# Real-world scenario:
# A company maintains a list of approved email domains.
# Write a Python program that:
# 1. Extracts the email domain from employee_email using string slicing or the split() method.
# 2. Checks whether the domain exists in approved_domains using in.
# 3. If it exists, print "Email domain is approved."
# 4. Otherwise, print "Email domain is not approved."
# 5. Change the email to "rahul@yahoo.com".
# 6. Use not in to check the new domain.

approved_domains = ["gmail.com", "outlook.com", "company.com"]

employee_email = "rahul@company.com"
email = "rahul@yahoo.com"

domain = employee_email.split("@")[1]
new_domain = email.split("@")[1]

if domain in approved_domains:
    print(f"Email domain is approved.")
    
if new_domain not in approved_domains:
    print(f"Email domain is not approved.")
print("================================================================================")
    
# Task 5 – Online Examination: Subject Eligibility.
# Real-world scenario:
# An educational institution maintains a list of subjects available for examination registration.
# Write a Python program that:
# 1. Checks whether "Python" exists in student_subjects using in.
# 2. Checks whether "Java" exists in student_subjects using in.
# 3. Checks whether "JavaScript" is not present using not in.
# 4. Checks whether "Python" is available in available_subjects.
# 5. Print appropriate messages for each condition.

available_subjects = ["Python", "Java", "SQL", "Data Science", "Web Development"]

student_subjects = ["Python", "SQL", "Data Science"]

if "Python" in student_subjects:
    print("Student has registered for Python.")
else:
    print("Student has not registered for Python.")

if "Java" in student_subjects:
    print("Student has registered for Java.")
else:
    print("Student has not registered for Java.")

if "JavaScript" not in student_subjects:
    print("JavaScript is not registered by the student.")
else:
    print("JavaScript is registered by the student.")

if "Python" in available_subjects:
    print("Python is available for examination.")
else:
    print("Python is not available for examination.")
print("================================================================================")

# 6 – Inventory Management System.
# Real-world scenario: A warehouse maintains available products and a customer's requested products.
# Write a program that checks each requested product:
# 1. Check whether "Laptop" exists in the warehouse.
# 2. Check whether "Mouse" exists in the warehouse.
# 3. Check whether "Webcam" is not in the warehouse.
# 4. Check whether "Keyboard" exists in the customer's order.
# 5. Print an appropriate message for each condition.

warehouse_products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

customer_order = ["Laptop", "Mouse", "Webcam"]

if "Laptop" in warehouse_products:
    print(f"Laptop is available in warehouse.")
else:
    print(f"Laptop is not available in warehouse.")

if "Mouse" in warehouse_products:
    print(f"Mouse is available in warehouse.")
else:
    print(f"Mouse is not available in warehouse.")
    
if "Webcam" not in warehouse_products:
    print(f"Webcam is out of stock.")
else:
    print(f"Webcam is available in warehouse.")
    
if "Keyboard" not in customer_order:
    print(f"Keyboard is not included in customer order.")
else:
    print(f"Keyboard is included in customer order.")
print("================================================================================")

# Task 7 – Banking System: Transaction Validation.
# Real-world scenario:
# A bank maintains a list of supported transaction types and a list of transactions requested by a customer.
# Write a Python program that performs these checks:
# 1. Check whether "Deposit" is supported by the bank using in.
# 2. Check whether "Loan Payment" is not supported by the bank using not in.
# 3. Check whether "Withdrawal" is requested by the customer using in.
# 4. Check whether "Fund Transfer" is not requested by the customer using not in.
# 5. Print appropriate messages for all four conditions.

supported_transactions = ["Deposit", "Withdrawal", "Balance Check", "Fund Transfer"]

customer_transactions = ["Deposit", "Withdrawal", "Loan Payment"]

if "Deposit" in supported_transactions:
    print(f"Deposit transaction is supported by the bank.")
else:
    print(f"Deposit transaction is not supported by the bank.")

if "Loan Payment" not in supported_transactions:
    print(f"Loan Payment transaction is not supported by the bank.")
else:
    print(f"Loan Payment transaction is supported by the bank.")

if "Withdrawal" in customer_transactions:
    print(f"Customer has requested Withdrawal.")
else:
    print(f"Customer has not requested Withdrawal.")

if "Fund Transfer" not in customer_transactions:
    print(f"Customer has not requested Fund Transfer.")
else:
    print(f"Customer has requested Fund Transfer.")
print("================================================================================")

# Task 8 – Login System: Username Validation
# Real-world scenario:
# A company maintains a list of registered usernames.
# Write a Python program that:
# 1. Checks whether login_username exists in registered_users using in.
# 2. If it exists, print "Username is registered."
# 3. Otherwise, print "Username is not registered."
# 4. Change login_username to "rohit".
# 5. Use not in to check whether the new username is not registered.
# 6. Change login_username to "amit" and check again using in.

registered_users = ["rahul", "amit", "priya", "neha", "vikas"]

login_username = "rahul"
changing_login_username = "rohit"
username = "amit"

if login_username in registered_users:
    print(f"Username is registered.")
    
if changing_login_username not in registered_users:
    print(f"Username is not registered.")
    
if username in registered_users:
    print(f"Username is registered.")
    
print("================================================================================")

# Task 9 – Movie Ticket Booking Validation.
# Scenario: A cinema has a list of available movie tickets.
# Your tasks:
# 1. Check whether "A2" exists in available_seats using in.
# 2. Change customer_seat to "C1" and check whether it is not available using not in.
# 3. Change customer_seat to "B2" and check whether it is available.

available_seats = ["A1", "A2", "A3", "B1", "B2", "B3"]

customer_seat = "A2"

if customer_seat in available_seats: print(f"Seat is available.")
if "c1" not in available_seats: print(f"Seat is not available.")
if "B2" in available_seats: print(f"Seat is available.")
print("================================================================================")

# Task 10 – Employee Department Validation.
# Your tasks:
# 1. Check whether the employee belongs to a department in the company using in.
# 2. Change employee_department to "Legal" and check whether it does not exist using not in.
# 3. Change employee_department to "Finance" and check whether it exists using in.

company_departments = ["HR", "IT", "Finance", "Sales", "Marketing"]

employee_department = "IT"

if employee_department in company_departments: print(f"Department exists in the company.")
if "Legal" not in company_departments: print(f"Department does not exist in the company.")
if "Finance" in company_departments: print(f"Department exists in the company.")
print("================================================================================")

# Dictionary Membership Validation
# Your tasks:
# 1. Check whether "name" exists in the dictionary using in.
# 2. Check whether "age" does not exist using not in.
# 3. Check whether "salary" exists using in.

employee_details = {
    "name": "Rahul",
    "department": "IT",
    "salary": 25000,
    "designation": "Developer"
}

if "name" in employee_details: print(f"Name key exists.")
if "age" not in employee_details: print(f"Age key does not exist.")
if "salary" in employee_details: print(f"Salary key exists.")
print("================================================================================")