# Day 3 — Weekly sales dictionary
# Calculate weekend sales and their revenue share, find the daily average, and classify days by sales performance.

sales = {
    "Monday": 1200,
    "Tuesday": 950,
    "Wednesday": 1500,
    "Thursday": 1100,
    "Friday": 2300,
    "Saturday": 3100,
    "Sunday": 1800
}
# print(sum(sales.values()))
# avg = sum(sales.values())/7
# print(f"avg daily sales :{round(avg,2)}")
# print(max(sales.values()))
# print(min(sales.values()))
# for key in sales.keys() :
#     if sales[key] > 1500 :
#         print(key)

weekend_sales=sales["Saturday"]+sales["Sunday"]
total_sales=sum(sales.values())
print("weekend:",weekend_sales)
print("% :",weekend_sales/total_sales*100)
avg = sum(sales.values())/len(sales)
count = 0
for value in sales.values():
    if value > avg :
        count += 1
print("number of days above avg:",count)

for key , value in sales.items():
    if value > avg :
        print(f"{key} : {value} $$$$ -Above average")
    else:
        print(f"{key} : {value} $$$$ -Below average")




