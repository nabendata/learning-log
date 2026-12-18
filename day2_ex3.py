# Day 2 — Employee payroll analysis
# Calculate weekly pay per employee and total payroll, filter employees by hours and identify the highest-paid employee.

employees = [
    {"name": "Adam", "hours": 40, "rate": 15},
    {"name": "Sara", "hours": 30, "rate": 16},
    {"name": "John", "hours": 35, "rate": 18},
    {"name": "Ali", "hours": 20, "rate": 14},
    {"name": "Emma", "hours": 40, "rate": 19}
]
for employee in employees :
    print(employee["name"])
for employee in employees :
    print(employee["name"],employee["hours"]*employee["rate"])
weekly_salary_expense = 0
for employee in employees :
    weekly_salary_expense += employee["hours"]*employee["rate"]
print(weekly_salary_expense)
for employee in employees :
    if employee["hours"]>=35 : 
        print(employee["name"])
for employee in employees :
    employee["Weekly_salary"] = employee["hours"]*employee["rate"]
highest_salary = 0
highest_paid_employee = ""
for employee in employees :
    if employee["Weekly_salary"]> highest_salary :
        highest_salary = employee["Weekly_salary"]
        highest_paid_employee = employee["name"]
print("highest paid employee" ,highest_paid_employee , highest_salary)


    