# # Program 1 – User Permission Management (&)
# user_permission = 3
# read_permission = 1
# write_permission = 2
# execute_permission = 4

# if user_permission & read_permission:
#     print("User has read permission.")
# else:
#     print("User does not have read permission.")

# # Program 2 - Manage User Permissions.
# user_permissions = user_permission | write_permission
# print(user_permissions)

# # Program 3 - Toggle Permissions
# user_permissions = user_permission ^ write_permission
# print(user_permissions)

# # Program 4 - Bitwise Operator(~)
# num = 5
# print(~num)
# # Program 5 – Left Shift (<<)
# print(num << 2)
# # Program 6 – Right Shift (>>)
# print(num >> 2)

# 1 – Your first practical assignment
# Imagine an application has three permissions:
# Write a Python program that checks:
# 1. Does the user have Read permission?
# 2. Does the user have Write permission?
# 3. Does the user have Execute permission?

# read_permission = 1
# write_permission = 2
# execute_permission = 4

# user_permissions = 5

# if user_permissions & read_permission:
#     print("User have Read permission.")
# else:
#     print("User does not have Read permission.")
# if user_permissions & write_permission:
#     print("User have write permission.")
# else:
#     print("User does not have write permission.")
# if user_permissions & execute_permission:
#     print("User have execute permission.")
# else:
#     print("User does not have execute permission.")


# 2 – Employee Feature Access Management

# Write a Python program to check whether the employee can:
# 1. View Dashboard.
# 2. View Salary.
# 3. Edit Employee.
# 4. Delete Employee.

# employee_permissions = 11

# view_dashboard = 1
# view_salary = 2
# edit_employee = 4
# delete_employee = 8

# employee_permissions &= view_dashboard
# employee_permissions &= view_salary
# employee_permissions &= edit_employee
# employee_permissions &= delete_employee

# print(f"Updated Permissios: {employee_permissions}")

# 3 – Granting permissions using Bitwise OR (|)
# Scenario: An employee currently has only View Dashboard permission.
# The manager wants to grant two additional permissions:
# - View Salary = 2
# - Edit Employee = 4
    
# emp_permissions = 1

# viewing_salary = 2
# editing_employee = 4

# emp_permissions |= viewing_salary
# emp_permissions |= editing_employee

# print(f"Updated Permisions: {emp_permissions}")

# Bitwise Operator XOR(^)
# emp_permisson = 7

# view_dashboard = 1
# view_salary = 2
# edit_employee = 4

# emp_permisson ^= view_dashboard
# emp_permisson ^= view_salary
# emp_permisson ^= edit_employee

# print(f"Updated Permissions: {emp_permisson}")


# emp_permisson ^= view_dashboard
# emp_permisson ^= view_salary
# emp_permisson ^= edit_employee

# print(f"Updated Permissions: {emp_permisson}")

# # Bitwise NOT(~)
# permission = 5
# # permission = ~permission
# # print(permission)
# # Bitwise left-shift(<<)
# permission1 = permission << 2
# print(permission1) 

# number = 6
# number = number << 3

# print(number)

# # Bitwise right-shift(>>)
# num = 48
# num = num >> 3
# print(num)

# Final practice challenge – Employee Permission System
# Scenario: An employee initially has permission value 3.
# Your tasks:
# 1. Grant Edit Employee permission using |=.
# 2. Grant Delete Employee permission using |=.
# 3. Toggle View Salary permission using ^=.
# 4. Remove Delete Employee permission using &= ~.
# 5. Print the final permission value.
# 6. Check which permissions are available using &.
emp_permissions = 3

view_dashboard = 1
view_salary = 2
edit_employee = 4
delete_employee = 8

emp_permissions |= edit_employee
print(f"1. Grant Edit Employee permission:{emp_permissions}")                           

emp_permissions |= delete_employee
print(f"2. Grant Delete Employee permission:{emp_permissions}")

emp_permissions ^= view_salary
print(f"3. Toggle View Salary permission:{emp_permissions}")

emp_permissions &= ~delete_employee
print(f"4. Remove Delete Employee permission:{emp_permissions}")

if emp_permissions & view_dashboard:
    print("Dashboard Access Granted")
else:
    print("Dashboard Access Denied")

if emp_permissions & view_salary:
    print("Salary Access Granted")
else:
    print("Salary Access Denied")

if emp_permissions & edit_employee:
    print("Edit Access Granted")
else:
    print("Edit Access Denied")

if emp_permissions & delete_employee:
    print("Delete Access Granted")
else:
    print("Delete Access Denied")