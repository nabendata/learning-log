# Day 4 — CSV department reporting
# Read employee records from CSV, convert numeric fields, and aggregate salary totals and counts by department.
# Calculate average salaries and export department_report.csv.

import csv

with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

#print(employees)
# print(employees[0])
# print(len(employees))
# print(type(employees[0]["salary"]))

for employee in employees:
   employee["employee_id"] = int(employee["employee_id"])
   employee["salary"] = int(employee["salary"])
   employee["experience"] = int(employee["experience"])

#print(employees)  
# print(type(employees[0]["employee_id"]))
# print(employees[0])

department_salary = {}

for employee in employees:
    department = employee["department"]
    salary = employee["salary"]
    if department in department_salary.keys():
        department_salary[department] += salary
    else :
        department_salary[department] = salary
    

#print(department_salary)

department_stats = {}
for employee in employees:
    department = employee["department"]
    salary = employee["salary"]
    if department not in department_stats:
        department_stats[department] = {
            "employee_count": 1,
            "total_salary": salary
        }
    else :
        department_stats[department]["employee_count"] += 1
        department_stats[department]["total_salary"] += salary
        

print(department_stats)

for department, stats in department_stats.items():
    stats["avg_salary"]=stats["total_salary"]/stats["employee_count"]

print(department_stats)


with open("department_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "department",
        "employee_count",
        "total_salary",
        "average_salary"
    ])

    for department, stats in department_stats.items():
        writer.writerow([department,stats["employee_count"],stats["total_salary"],stats["avg_salary"]])