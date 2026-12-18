# Day 2 — Weekly sales analysis
# Calculate average sales, count above-average days, filter sales above 1500 and assess the weekly total.

sales = [1250, 980, 1570, 890, 2100, 2450, 1800]
avg = sum(sales)/len(sales)
print("avg ", avg)
count=0
for sale in sales : 
    if sale > avg : count += 1
print("days above avg",count)
new_list = []
for sale in sales : 
    if sale > 1500 : new_list.append(sale)
print("days above 1500",new_list)
print(sum(new_list))
if sum(sales)> 10000 :print("Good week")
else :print("Bad week")