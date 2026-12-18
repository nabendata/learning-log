# Day 3 — Dictionary operations
# Update product details, add and remove keys, and iterate through dictionary items.

product = {
    "name": "Alex",
    "price": 25,
    "quantity": 2800,
    "category" :"Electronics"
}

#for key , value in product.items() :
#    print(f" {key}:{ value}")

product["name"]="Laptop"
product["price"]=850
product["quantity"]=5
product["brand"]="Lenovo"

#for key , value in product.items() :
#    print(f" {key}:{ value}")
    
del product["category"]
removed_brand = product.pop("brand")
print("Removed brand : ",removed_brand)
for key ,value in product.items():
    print(f"{key} : {value}")
