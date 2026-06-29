# 1
age = input("Enter your age: ")

try:
    next_year = int(age) + 1
except ValueError:
    print("error! Age must be a number. ")
    exit(1)
print("Next year you will be", next_year)
#2
# a = int(input("First number: "))
b = int(input("Second number: "))
try:
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero. ")

# 3
numbers = [10, 20, 30]
index = int(input("Choose index: "))
try:
    print(numbers[index])
except IndexError:
    print("Index not found.")

# 4
prices = {
    "apple": 3,
    "banana": 5
}

item = input("Enter item: ")
try:
    print(prices[item])
except KeyError:
    print("Item not found.")

# 5
numbers = [100, 200, 300]
try:
    index = int(input("Choose index: "))
except ValueError:
    print("erorr! please enter only number")
try:
    divider = int(input("Choose divider: "))
except IndexError:
    print("out of range")
try:
    result = numbers[index] / divider
except ZeroDivisionError:
    print("Cannot divide by zero.")
print(result)

# 6
try:
    score = int(input("Enter score: "))
    print("Your score is", score)
except ValueError:
    print("Invalid score.")
finally:
    print("Check finished.")
# 7
f', a# name = input("Enter your name: ")
if name == "admin":
    print("Welcome admin")
else:
    print("Welcome user")
# It's a syntax error because there was no colon after the 'ind in our case/n
# , a try/except block won't help because it's a syntax issue, not a logical one."

# 8
price = 100
discount = 20

final_price = price - discount / 100
print(final_price)

# fix
final_price = price - (price * (discount / 100))
print(final_price)

# 1.output= 98.8
# 2. output=80

