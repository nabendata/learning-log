# Day 1 — Sales validation
# Exclude negative sales values and summarize the remaining sales with count, sum, mean and maximum.

sales = [120, 85, 200, 0, 150, -20, 90, 300]
valid_sales = []
for sale in sales:
    if sale >= 0 : valid_sales.append(sale)
print("valid sales", valid_sales)
print("Total sales ",sum(valid_sales) )
print("average sales",sum(valid_sales)/len(valid_sales))
print("highst sale", max(valid_sales))
print("valid sales", len(valid_sales))