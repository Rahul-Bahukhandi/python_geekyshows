# AND Operator.

# Real-World Example: ATM withdrawal.
# . Account balance is sufficient AND, . ATM Pin is correct.

# account_balance = 10000
# withdrawal_amount = 5000
# pin_correct = True

# balance_sufficient = account_balance >= withdrawal_amount
# withdrawal_allowed = balance_sufficient and pin_correct

# print(withdrawal_allowed)

# OR Operator.

# Real-World Example: Student Discount
# A college offers a discount if:
# . Student age is below 18 OR, . student has a valid student ID.

# student_age = 20
# valid_student_id = True

# age_eligible = student_age < 18
# discount_eligible = age_eligible or valid_student_id

# print(discount_eligible)

# NOT operator.

# Real-World Example: Account Status

# account_blocked = False
# account_active = not account_blocked
# print(account_active)

# Task 27 – ATM Withdrawal Verification
# Scenario: A bank ATM checks two conditions before allowing a withdrawal.
# Your tasks:
# 1. Check whether the account balance is greater than or equal to the withdrawal amount.
# 2. Check whether the PIN is correct.
# 3. Use the and operator to check whether withdrawal is allowed.
# 4. Use the not operator to check whether the PIN is incorrect.

account_balance = 15000
withdrawal_amount = 5000
pin_correct = True

balance_sufficient = account_balance >= withdrawal_amount
withdrawal_allowed = balance_sufficient and pin_correct
pin_incorrect = not pin_correct

print(f"Is Account Balance Sufficient? {balance_sufficient}")
print(f"Is PIN correct? {pin_correct}")
print(f"Is Withdraw Allowed? {withdrawal_allowed}")
print(f"Is PIN incorrect? {pin_incorrect}")
print("===================================================")

# Task 28 – Online Shopping Discount Eligibility
# Scenario: An online shopping website provides a special discount if either condition is satisfied:
# - Customer is a premium member.
# - Shopping amount is ₹5,000 or more.
# Your tasks:
# 1. Check whether the shopping amount is greater than or equal to ₹5,000.
# 2. Check whether the customer is a premium member.
# 3. Use the or operator to determine discount eligibility.
# 4. Use the not operator to check whether the customer is NOT a premium member.

shopping_amount = 3000
premium_member = False
minimum_shopping_amount = 5000

amount_sufficient = shopping_amount >= minimum_shopping_amount
discount_eligibility = amount_sufficient or premium_member
customer_membership = not premium_member

print(f"Is shopping amount sufficient? {amount_sufficient}")
print(f"Is customer a premium member? {premium_member}")
print(f"Is customer eligible for discount? {discount_eligibility}")
print(f"Is customer not a premium member? {customer_membership}")
print("============================================================")

# Task 29 – Employee Job Eligibility
# Scenario: A company has two ways to qualify for an interview:
# - The candidate must have at least 60 marks AND at least 2 years of experience.
# - OR the candidate must have a valid referral.
# Your tasks
# 1. Check whether candidate marks are greater than or equal to minimum marks.
# 2. Check whether experience is greater than or equal to minimum experience.
# 3. Check whether both marks and experience requirements are satisfied using and.
# 4. Check overall interview eligibility using or with the referral condition.

candidate_marks = 65
minimum_marks = 60

experience_years = 1
minimum_experience = 2

valid_referral = True

sufficient_marks = candidate_marks >= minimum_marks
sufficient_experience = experience_years >= minimum_experience
sufficient_requirements = sufficient_marks and sufficient_experience
candidate_eligibility = sufficient_requirements or valid_referral

print(f"Are candidate marks sufficient? {sufficient_marks}")
print(f"Is candidate experience sufficient? {sufficient_experience}")
print(f"Are both marks and experience sufficient? {sufficient_requirements}")
print(f"Is candidate eligible for interview? {candidate_eligibility}")
print("============================================================")

# Task 30 – Bank Loan Eligibility
# A bank approves a loan if:
# - The applicant's salary is at least ₹30,000 AND their credit score is at least 700.
# - OR the applicant has an approved guarantor.
# Your tasks:
# 1. Check salary eligibility.
# 2. Check credit score eligibility.
# 3. Combine salary and credit score using and.
# 4. Check final loan eligibility using or and the guarantor condition.

monthly_salary = 35000
minimum_salary = 30000

credit_score = 650
minimum_credit_score = 700

approved_guarantor = True

salary_and_credit_score_eligibility = (monthly_salary >= minimum_salary) and (
    credit_score >= minimum_credit_score
)

loan_eligibility = salary_and_credit_score_eligibility or approved_guarantor

print(f"1. Is applicant eligible for loan: {loan_eligibility}")
print("============================================================")

# Task 31 – Logical Operators Practice
# Find the output of these expressions without running Python first:
# 1. a and b
# 2. a or b
# 3. not a
# 4. not b
# 5. a and c
# 6. a or b and c
# 7. (a or b) and c
# 8. not a or c
# Write the answers as True or False.

# a = True
# b = False
# c = True

# print(f"1. {a and b}")
# print(f"2. {a or b}")
# print(f"3. {not a}")
# print(f"4. {not b}")
# print(f"5. {a and c}")
# print(f"6. {a or b and c}")
# print(f"7. {(a or b) and c}")
# print(f"8. {not a or c}")

# Task 33 – Real-world logical operators
# Scenario: Employee Attendance and Bonus Eligibility

# A company gives an employee a bonus if:
# - Attendance is at least 90% AND performance score is at least 80.
# - OR the employee has special management approval.

# Your tasks:
# 1. Check attendance eligibility.
# 2. Check performance eligibility.
# 3. Combine attendance and performance using and.
# 4. Determine final bonus eligibility using or.
# 5. Check whether management approval is NOT granted using not.

attendance_percentage = 95
minimum_attendance = 90

performance_score = 75
minimum_performance = 80

management_approval = True

attendance_and_performance_eligibility = (
    attendance_percentage >= minimum_attendance
) and (performance_score >= minimum_performance)

final_bonus_eligibility = attendance_and_performance_eligibility or management_approval
checking_management_approval = not management_approval


print(
    f"1.Is employee eligible forn bonus? {final_bonus_eligibility}\n 2.Is management approval not granted? {checking_management_approval}"
)
print(f"============================================================================")

# Task 38 – Employee Promotion Eligibility
# Scenario: A company promotes an employee if:
# - Experience is at least 3 years AND performance score is at least 85.
# - OR the employee has special management approval.
# - However, the employee must be active in the company.
# Your tasks:
# 1. Check experience eligibility.
# 2. Check performance eligibility.
# 3. Combine experience and performance using and.
# 4. Combine the result with management approval using or.
# 5. Finally, combine everything with employee_active using and.

employee_active = True

experience_years = 4
minimum_experience = 3

performance_score = 80
minimum_performance = 85

management_approval = True

promotion_eligibile = (
    (
        (experience_years >= minimum_experience)
        and (performance_score >= minimum_performance)
    )
    or management_approval
) and employee_active

print(f"Is employee eligible for promotion?{promotion_eligibile}")
print(f"============================================================================")
