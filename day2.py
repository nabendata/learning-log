# Day 2 — Filtering and aggregation
# Count numbers greater than or equal to 10 and calculate the sum of even numbers.

numbers = [12, 7, 25, 4, 18, 30, 9]
#for num in numbers : print(num)
#for num in numbers : 
 #   if num % 2 == 0 :print(num)  
#for num in numbers :
 #   if num >= 10 :
  #      print(num)
j= 0
for num in numbers :
   if num >= 10 :
       j += 1
print(j)

total = 0
for num in numbers : 
    if num % 2 == 0 : total += num 
print(total)
