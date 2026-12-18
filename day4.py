# Day 4 — Product revenue analysis
# Calculate quantities and product revenues, identify high-revenue products, and compare their average and revenue shares.

sales = [
    {"product": "Burger", "quantity": 25, "price": 8.5},
    {"product": "Fries", "quantity": 40, "price": 4.0},
    {"product": "Cola", "quantity": 30, "price": 3.0},
    {"product": "Hotdog", "quantity": 15, "price": 6.5},
    {"product": "Milkshake", "quantity": 20, "price": 5.5}
]
# for sale in sales:
#     print(sale["product"])

total_sales=0

for sale in sales:
    total_sales += (sale["quantity"])
#print(total_sales)

for sale in sales:
    sale["revenue"]=sale["quantity"]*sale["price"]
    #print(sale["product"], sale["revenue"])

total_revenue=0
for sale in sales:
    total_revenue += sale["revenue"]
#print(total_revenue) 

highest_revenue = 0
best_product=""

for sale in sales:
    if sale["revenue"]>highest_revenue :
        highest_revenue = sale["revenue"]
        best_product =sale["product"]
#print(best_product)
high_revenue_product = []
avg = 0
for sale in sales :
    if sale["revenue"]>=100 :
        print(sale["product"],sale["revenue"])
        high_revenue_product.append(sale)
print(high_revenue_product)
for sale in high_revenue_product:
    avg += sale["revenue"]
avg = avg/len(high_revenue_product)
print(round(avg,2))

for sale in high_revenue_product:
    if sale["revenue"]>avg:
        print(sale["product"],"Above avg in the high revenue products")
    print(sale["product"],round((sale["revenue"]/total_revenue)*100,2), "%")    