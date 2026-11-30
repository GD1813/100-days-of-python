# Day 29 - Product of All Factors

## 📖 Description

This is my **Day 29** program for the **100 Days of Python** challenge.

The program accepts an integer from the user and calculates the **product of all the factors** of that number.

A factor is a number that divides another number exactly without leaving a remainder.

For example, the factors of 12 are:

1, 2, 3, 4, 6, 12

Therefore:

1 × 2 × 3 × 4 × 6 × 12 = 1728

---

## 💻 Program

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

---

## ▶️ Sample Output

![Program Output](output.png)

---

## 📚 Concepts Practiced

- Variables
- User Input
- Type Conversion (`int()`)
- `abs()` Function
- `for` Loop
- `range()` Function
- Modulus Operator (`%`)
- Divisibility
- Conditional Statements (`if` and `else`)
- Comparison Operators
- Accumulator Variable
- Multiplication Assignment Operator (`*=`)
- f-Strings
- `print()` Function

---

## 🎯 What I Learned

- How to find all the factors of a number.
- How to calculate the product of all factors.
- How to check divisibility using the modulus operator (`%`).
- How to use a `for` loop to check every possible factor.
- How to use an accumulator variable to store a running product.
- How to multiply each valid factor using `*=`.
- How to handle zero as an input.
- How to reuse the factor-checking logic from previous problems.

---

## 🔑 Important Technique

    product = 1

    for i in range(1, num + 1):
        if num % i == 0:
            product *= i

The variable `product` acts as an **accumulator**.

Whenever a factor is found, it is multiplied by the current value of `product`. After the loop finishes, `product` contains the product of all factors.

---

**Challenge:** 100 Days of Python  
**Day:** 29/100 ✅