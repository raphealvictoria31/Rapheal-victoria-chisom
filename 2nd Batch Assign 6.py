'''
Exercise 6 — Multiplication Table & Pattern Generator
Topics: Functions · Nested Loops · If statements

Write a function `print_pattern_table(n)` that:
- Prints multiplication tables from 1 to n.
- Uses nested loops.
- Highlights (with *) all multiples of 3, 5, and 7 using if conditions.
- Also prints a visual pattern (e.g., triangle or square) based on n.

In main code, generate patterns for n = 10 and n = 15.

'''
def triangle(n):
    for i in range(1, n+1):
        print("*"*i)

def square(n):
    for i in range(1, n+1):
        print("*"* n)



def print_pattern_table(n):
    triangle(n)
    for i in range(1, n+1):
        for j in range(1, n+1):
            my_product = i*j
            if my_product % 3 == 0 or my_product % 5 == 0 or my_product % 7 == 0:
                print(f"*{i} * {j} = {my_product}*")
            else:
                print(f"{i} * {j} = {my_product}")
    square(n)

print_pattern_table(10)
print_pattern_table(15)


