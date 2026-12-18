# Day 1 — FizzBuzz
# Practice loops, divisibility and conditional branches for integers 1 through 100.

for i in range(1 ,101):
    if (i % 15 == 0) : print("FizzBuzz")
    elif i % 3 == 0 : print("Fizz")
    elif i % 5 == 0 : print("Buzz")
    else : print(i)
    