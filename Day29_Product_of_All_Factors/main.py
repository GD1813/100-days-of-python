# Day 29 - Product of All Factors

num = abs(int(input("Enter the number: ")))

product = 1

if num == 0:
    product = 0
else:
    for i in range(1, num + 1):
        if num % i == 0:
            product *= i

print(f"The product of all factors is {product}.")