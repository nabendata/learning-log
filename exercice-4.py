# Day 1 — Price and discount functions
# Write reusable functions for a price total and a percentage discount.

def calculate_total(prices):
    result = sum(prices)
    return result

prices = [1 , 545 , 9]
print(calculate_total(prices))

def calculate_discount(prices, discount):
    final_price = sum(prices) - sum(prices)*discount 
    return final_price

print(calculate_discount(prices,0.1))

