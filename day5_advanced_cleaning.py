# Day 5 — Advanced cleaning and report draft
# Use per-record copies, string normalization, numeric conversion, exception handling and positive-salary validation.
# Practice creating a report function for valid and rejected records; the reporting section is an unfinished learning draft.


employees = [
    {"name": " Adam ", "department": "it", "salary": "4200"},
    {"name": "sarah", "department": "HR", "salary": "3100"},
    {"name": "OMAR", "department": " IT ", "salary": "unknown"},
    {"name": "Lisa", "department": "finance", "salary": None},
    {"name": "david ", "department": "it", "salary": "5100"},
    {"name": "Emma", "department": "hr", "salary": 3300},
    {"name": "John", "department": "IT", "salary": "-2000"},
    {"name": "Maria", "department": "finance", "salary": "4500"},
    {"name": " Alex ", "department": "HR", "salary": ""}
]

def clean_employees(employees):
    new_list = []
    for employee in employees:
        employee = employee.copy()
        for key , value in employee.items():
            if key == "name" :
                employee[key]=value.strip().title()
            if key == "department":
                employee[key]=value.strip().upper()
            if key == "salary":
                try:
                    employee[key]=int(value)
                    if employee[key] > 0 :
                        new_list.append(employee)
                except (ValueError,TypeError):
                    continue
    return new_list


# print("Cleaned:", clean_employees(employees))
# print("Original:", employees)

def generate_report(clean_employees):
    valid_records = len(clean_employees)
    total_salary = 0
    highest_salary=""
    highest_paid =""
    for clean_employee in clean_employees:
        for key in clean_employee:
            if key == "salary":
                if clean_employee[key]>highest_salary:
                    total_salary += clean_employee[key]
    return valid_records,

print("total records : ", len(employees))
print("valid records :", generate_report(employees))
print("rejected records :",len(employees) -generate_report(employees)  )