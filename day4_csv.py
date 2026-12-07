import csv

with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

#print(employees)
print(employees[0])
print(len(employees))
print(type(employees[0]["salary"]))