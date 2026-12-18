# Day 1 — Customer order record
# Store order details in a dictionary, append an item and format the order summary.

order = {"Customer": "Alex",
            "Order-number": 105,
            "Items": ["Burger", "Fries", "Cola"],
            "Total": 18.50+8.5 }
order["Items"].append("cheeseburger")
print("customer :",order["Customer"])
print("Order-number:",order["Order-number"])
print("Items :", ",".join(order["Items"]))
print(f"Total: {order['Total']:.2f} EUR")