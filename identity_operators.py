# Task 1: Employee ID Verification
# Scenario: An HR system stores an employee ID. Two variables refer to the same employee ID object.

# Your task:
# 1. Create employee_id = 101.
# 2. Assign verified_employee_id = employee_id.
# 3. Check whether both variables refer to the same object using is.
# 4. Check whether they refer to different objects using is not.

employee_id = 101
verified_employee_id = employee_id

checking_emp_id = verified_employee_id is employee_id

print(f"1. Both variables refer to the same object: {checking_emp_id}")

checking_emp_id = verified_employee_id is not employee_id
print(f"2. Both variables refer to different objects: {checking_emp_id}")
print("==========================================================================")

# Task 2: Shopping Cart Reference
# Scenario: An e-commerce website maintains a customer's shopping cart.
# Your task:
# 1. Check whether shopping_cart and backup_cart refer to the same object.
# 2. Check whether shopping_cart and new_cart refer to the same object.
# 3. Check whether shopping_cart and new_cart have equal values using ==.

shopping_cart = ["Laptop", "Mouse", "Keyboard"]
backup_cart = shopping_cart
new_cart = ["Laptop", "Mouse", "Keyboard"]

checking_cart1 = shopping_cart is backup_cart
checking_cart2 = shopping_cart is new_cart
checking_cart3 = shopping_cart == new_cart

print(checking_cart1)
print(checking_cart2)
print(checking_cart3)
print("==========================================================================")

# Task 3: Customer Account Status
# Scenario: A banking application checks whether a customer's account status refers to the same object as the system's active status.
# Your task:
# 1. Check whether account_status is system_status.
# 2. Check whether account_status is not customer_status.
# 3. Check whether customer_status is system_status.

account_status = None
system_status = None
customer_status = "Active"

checking_status1 = account_status is system_status
checking_status2 = account_status is not customer_status
checking_status3 = customer_status is system_status

print(checking_status1)
print(checking_status2)
print(checking_status3)
print("==========================================================================")

# Database Connection
# Scenario: An application maintains a database connection object.
# Your task:
# 1. Check whether the database and backup connections are the same object.
# 2. Check whether the database and new connections are different objects.
# 3. Check whether backup and new connections are the same object.

database_connection = object()
backup_connection = database_connection
new_connection = object()

checking_connection1 = database_connection is backup_connection
checking_connection2 = database_connection is not new_connection
checking_connection3 = backup_connection is new_connection

print(checking_connection1)
print(checking_connection2)
print(checking_connection3)
print("==========================================================================")

# Task 5: User Session Management
# Scenario: A website checks whether two session variables point to the same session object.
# Your task:
# 1. Check whether user_session is active_session.
# 2. Check whether user_session is another_session.
# 3. Check whether user_session is not another_session.
# 4. Check whether user_session == another_session.

user_session = {"username": "rahul", "logged_in": True}
active_session = user_session
another_session = {"username": "rahul", "logged_in": True}

checking_session1 = user_session is active_session
checking_session2 = user_session is another_session
checking_session3 = user_session is not another_session
checking_session4 = user_session == another_session

print(checking_session1)
print(checking_session2)
print(checking_session3)
print(checking_session4)
print("==========================================================================")
