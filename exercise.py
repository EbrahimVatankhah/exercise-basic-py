# 01 
def greet(name):
    print(f"Hello , {name} Nice to meet you!")

user_input = input("What is your name? ")
greet(user_input)













# 02
def even_odd(num):
    if num % 2 == 0:
        print(f"{num} is an even number")
    else:
        print(f"{num} is an odd number")

user_number = input("What is your number? ")
even_odd(int(user_number))











# 03
def temp_converter(celsius):
    fahrenheit = celsius * 1.8 + 32
    print(f"{celsius}°C is {fahrenheit}°F")

user_input = input("Enter a temperature in Celsius: ")
temp_converter(float(user_input))













# 04
favorite_foods = ["Pizza", "Pasta Chicken Alfredo", "Burger", "Roast Beef", "Risotto"]

for index, food in enumerate(favorite_foods, start=1):
    print(f"{index}. {food}")















# 05
def sum_numbers(n):
    total = 0
    for i in range(1, n+1):
        total += i
    print(f"The sum of numbers from 1 to {n} is {total}")

sum_numbers(5)












# 06
vowels = ['a', 'e', 'i', 'o', 'u']

def vowel_count(word):
    count = 0
    for letter in word.lower():
        if letter in vowels:
            count += 1
    return count

print(vowel_count('hello'))
print(vowel_count('world'))








# 07
def calculator(a,b,operator):
    if operator == "+":
        return a+b
    elif operator == "-":
        return a-b
    elif operator == "*":
        return a*b
    elif operator == "/":
        return a/b
    else:
        return 0


print(calculator(10, 5, "+"))
print(calculator(10, 5, "-"))
print(calculator(10, 5, "*"))
print(calculator(10, 5, "/"))












# 08
def fizz_buzz(num):
    if num % 3 == 0 and num % 5 == 0:
        return "FizzBuzz"
    elif num % 3 == 0:
        return "Fizz"
    elif num % 5 == 0:
        return "Buzz"
    else:
        return num
print(fizz_buzz(15))
