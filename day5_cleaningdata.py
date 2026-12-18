# Day 5 — Basic employee data cleaning
# Normalize names and departments, convert salaries to integers and exclude records with missing salaries.


employees = [
    {"name": " Adam ", "department": "IT", "salary": "4200"},
    {"name": "sarah", "department": "hr", "salary": 3100},
    {"name": "OMAR", "department": "it", "salary": "4800"},
    {"name": "Lisa", "department": " Finance ", "salary": None},
    {"name": "david ", "department": "IT", "salary": "5100"},
    {"name": "Emma", "department": "HR", "salary": 3300},
    {"name": "John", "department": "it", "salary": None}
]
cleaned_employees =[]
for employee in employees :
    for key , value in employee.items():
        if key == "salary":
            if employee[key] is not None :
                employee[key]=int(employee[key])
                cleaned_employees.append(employee)
        if key == "name":
            employee[key]=value.strip().title()
        if key == "department":
            employee[key]=value.strip().upper()

print(cleaned_employees)