# 🐍 Python Practice Problems

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Learning-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

*A collection of fundamental Python exercises to build programming skills*

[Getting Started](#-getting-started) • [Problems](#-problems) • [Contributing](#-contributing)

</div>

---



## 🎯 About

This repository contains my solutions to 8 fundamental Python programming exercises. These problems cover essential concepts including:

- ✅ User input and output
- ✅ Functions and parameters
- ✅ Conditional statements
- ✅ Loops and iteration
- ✅ Lists and data structures
- ✅ String manipulation
- ✅ Type conversion

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- A code editor (VS Code, PyCharm, etc.)


## 💻 Problems

### 1. Personal Greeting
**Concept:** User Input, Functions, F-strings

Creates a personalized greeting message based on user input.

```python
def greet(name):
    print(f"Hello, {name}! Nice to meet you!")

user_input = input("What is your name? ")
greet(user_input)
```

**Output:**
```
What is your name? Alice
Hello, Alice! Nice to meet you!
```

---

### 2. Even or Odd Checker
**Concept:** Modulo Operator, Conditionals

Determines whether a number is even or odd using the modulo operator.

```python
def even_odd(num):
    if num % 2 == 0:
        print(f"{num} is an even number")
    else:
        print(f"{num} is an odd number")

user_number = input("What is your number? ")
even_odd(int(user_number))
```

**Output:**
```
What is your number? 7
7 is an odd number
```

---

### 3. Temperature Converter
**Concept:** Mathematical Operations, Float Conversion

Converts Celsius temperatures to Fahrenheit using the formula: `F = C × 1.8 + 32`

```python
def temp_converter(celsius):
    fahrenheit = celsius * 1.8 + 32
    print(f"{celsius}°C is {fahrenheit}°F")

user_input = input("Enter a temperature in Celsius: ")
temp_converter(float(user_input))
```

**Output:**
```
Enter a temperature in Celsius: 25
25.0°C is 77.0°F
```

---

### 4. Favorite Foods List
**Concept:** Lists, Enumerate, For Loops

Displays a numbered list of favorite foods using Python's enumerate function.

```python
favorite_foods = ["Pizza", "Pasta Chicken Alfredo", "Burger", "Roast Beef", "Risotto"]

for index, food in enumerate(favorite_foods, start=1):
    print(f"{index}. {food}")
```

**Output:**
```
1. Pizza
2. Pasta Chicken Alfredo
3. Burger
4. Roast Beef
5. Risotto
```

---

### 5. Sum Calculator
**Concept:** For Loops, Range, Accumulation

Calculates the sum of all numbers from 1 to N.

```python
def sum_numbers(n):
    total = 0
    for i in range(1, n+1):
        total += i
    print(f"The sum of numbers from 1 to {n} is {total}")

sum_numbers(5)
```

**Output:**
```
The sum of numbers from 1 to 5 is 15
```

---

### 6. Vowel Counter
**Concept:** String Iteration, Membership Testing

Counts the number of vowels in a given word (case-insensitive).

```python
vowels = ['a', 'e', 'i', 'o', 'u']

def vowel_count(word):
    count = 0
    for letter in word.lower():
        if letter in vowels:
            count += 1
    return count

print(vowel_count('hello'))  # Output: 2
print(vowel_count('world'))  # Output: 1
```

**Output:**
```
2
1
```

---

### 7. Simple Calculator
**Concept:** Functions, Multiple Parameters, Conditionals

A basic calculator that performs arithmetic operations.

```python
def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    else:
        return 0

print(calculator(10, 5, "+"))   # Output: 15
print(calculator(10, 5, "-"))   # Output: 5
print(calculator(10, 5, "*"))   # Output: 50
print(calculator(10, 5, "/"))   # Output: 2.0
```

**Output:**
```
15
5
50
2.0
```

---

### 8. FizzBuzz
**Concept:** Modulo, Boolean Logic, Conditionals

The classic FizzBuzz problem - returns "Fizz" for multiples of 3, "Buzz" for multiples of 5, and "FizzBuzz" for multiples of both.

```python
def fizz_buzz(num):
    if num % 3 == 0 and num % 5 == 0:
        return "FizzBuzz"
    elif num % 3 == 0:
        return "Fizz"
    elif num % 5 == 0:
        return "Buzz"
    else:
        return num

print(fizz_buzz(15))  # Output: FizzBuzz
```

**Output:**
```
FizzBuzz
```

---

## 🎓 What I Learned

Through these exercises, I gained hands-on experience with:

- 🔹 **Functions**: Creating reusable code blocks with parameters and return values
- 🔹 **Type Conversion**: Working with `int()`, `float()`, and `str()`
- 🔹 **String Formatting**: Using f-strings for clean, readable output
- 🔹 **Control Flow**: Implementing if/elif/else logic
- 🔹 **Loops**: Iterating with for loops and range()
- 🔹 **Data Structures**: Working with lists and the enumerate function
- 🔹 **Boolean Logic**: Using `and`, `or`, and comparison operators
- 🔹 **Problem Solving**: Breaking down problems into logical steps

---
