# Day 5 — Employee salary analysis
# Filter IT employees, compute total and average IT salary, identify the highest-paid IT employee and compare with the overall average.


employees = [
    {"name": "Adam", "department": "IT", "salary": 4200},
    {"name": "Sarah", "department": "HR", "salary": 3100},
    {"name": "Omar", "department": "IT", "salary": 4800},
    {"name": "Lisa", "department": "Finance", "salary": 3900},
    {"name": "David", "department": "IT", "salary": 5100},
    {"name": "Emma", "department": "HR", "salary": 3300}
]

it_department = []
total_it_salary= 0
count = 0
highest_paid_it=""
highest_salary = 0
total_salary = 0
for employee in employees:
    salary=employee["salary"]
    department = employee["department"]
    name = employee["name"]
    total_salary += salary
    if department == "IT" :
        if salary > highest_salary :
            highest_salary = salary
            highest_paid_it = name
        it_department.append(name)
        total_it_salary += salary
        count += 1
print(it_department)
print(total_it_salary)
print(count)
print ("avg :",total_it_salary/count)
print(highest_salary,highest_paid_it)
print(total_salary, "and the diff is" ,(total_it_salary/count)-(total_salary/len(employees)))
