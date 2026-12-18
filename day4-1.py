# Day 4 — Reusable sales analysis functions
# Define functions for revenues, quantities, average revenue, filtering by revenue and identifying the top product.

sales = [
    {"product": "Laptop", "quantity": 12, "price": 899.99},
    {"product": "Monitor", "quantity": 18, "price": 249.50},
    {"product": "Keyboard", "quantity": 45, "price": 59.99},
    {"product": "Mouse", "quantity": 60, "price": 29.99},
    {"product": "Headphones", "quantity": 32, "price": 89.99},
    {"product": "Webcam", "quantity": 15, "price": 49.99},
    {"product": "SSD", "quantity": 28, "price": 119.99},
    {"product": "Tablet", "quantity": 9, "price": 399.99}
]
def calculate_revenue(quantity,price):
    return quantity*price

def total_quantity(sales):
    total = 0
    for sale in sales :
        total += sale["quantity"]
    return total

def total_revenue(sales):
    revenue = 0
    for sale in sales:
        revenue += calculate_revenue(sale["quantity"],sale["price"])
    return revenue

def average_revenue(sales):
    if len(sales) == 0 : 
        return 0
    return total_revenue(sales)/len(sales)

def filter_products(sales, threshold):
    filtered_data=[]
    for sale in sales :
        if calculate_revenue(sale["quantity"],sale["price"]) > threshold:
            filtered_data.append(sale)
    return filtered_data

# print(calculate_revenue(2 , 45))
# print(total_quantity(sales))

# print(total_revenue(sales))

# print(average_revenue(sales))
# print(filter_products(sales,1000))

def highest_revenue_product(sales):
    if sales == [] :
        return "wa khawya dataset"
    highest_revenue=0
    highest_revenue_product = ""
    for sale in sales :
        if calculate_revenue(sale["quantity"],sale["price"])>highest_revenue :
            highest_revenue = calculate_revenue(sale["quantity"],sale["price"])
            highest_revenue_product = sale["product"]
    return highest_revenue_product

print(highest_revenue_product(sales))


        