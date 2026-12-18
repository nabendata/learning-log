# Day 2 — Employee pay dictionary
# Access and update dictionary fields, calculate weekly pay and estimate monthly pay.

employee = {
    "name": "Adam",
    "hours": 30,
    "hourly_rate": 15
}
print(employee["name"])
print(employee["hours"]*employee["hourly_rate"])
employee["hours"]=40
print(employee["hours"]*employee["hourly_rate"])
employee["weekly_salary"]=employee["hours"]*employee["hourly_rate"]
for key, value in employee.items():
    print(key , value)
print(employee["hours"]*employee["hourly_rate"]*52/12)
