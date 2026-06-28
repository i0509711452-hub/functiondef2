#
# def add():
#     num1 = int(input("enter your number"))
#     num2 = int(input("enter your number"))
#     print(num1+num2)
# add()
#
# def subtract ():
#     num1= int(input("enter your number"))
#     num2= int(input("enter your number"))
#     print(num1-num2)
# subtract ()
#
# def multiply():
#     num1 = int(input("enter your number"))
#     num2 = int(input("enter your number"))
#     print(num1*num2)
# multiply()

# def divide():
#     num1 = int(input("enter your number"))
#     num2 = int(input("enter your number"))
#     print(num1//num2)
# divide()
#
#
# def math (action,num1,num2):
#     if action=="+":
#         print(num1+num2)
#     elif action=="-":
#         print(num1-num2)
#     elif action=="//":
#         print(num1//num2)
#     else:
#         action =="*"
#         print(num1*num2)
# action =input("enter your action:")
# num1 = int(input("enter your number:"))
# num2 = int(input("enter your number:"))
#
# math(action,num1,num2)
#
#
def greet (name):
    print("hallo", name)
greet("Agent x")
# 2
def add (a,b):
    print(a+b)
add(3,4)

# 3
def square (n):
    print(n**2)
square(5)
square(12)
# 4

def greet_with_title (name, title="Agent"):
    print("hallo", name, title)
greet_with_title("bob")
greet_with_title("bob", "person")



# 5
def describe(name,level,active):
    print("name",name )
    print("level",level)
    print("active",active)
describe (name="Agent x", level=5, active=True)
describe(level=5, active=True,name="Agent x")

# 6
def multiply(a,b=2):
    print(a*b)
multiply(5)
multiply(5,3)

# 7
def largest(a,b,c):
    if a>=b and a>=c:
        print("a he is bigger")
    elif b>=a and b>=c:
        print("b he is bigger")
    else:
        print("c he is bigger")
largest(3,8,5)
largest(10,2,7)
largest(4,4,1)

# 8
def show_fahrenheit(c):
    print((c*9/5)+32)
show_fahrenheit(0)
show_fahrenheit(100)
show_fahrenheit(37.5)

# 9
def check_even(n):
    if n%2==0:
        print( "is even")
    else:
        print( "is odd")
check_even(4)
check_even(7)

# 10
def summarize(items):
    total_sum = 0
    smallest = items[0]
    largest = items[0]

    for num in items:
        total_sum += num

        if num < smallest:
            smallest = num

        if num > largest:
            largest = num

    print(f"Sum: {total_sum}")
    print(f"Smallest: {smallest}")
    print(f"Largest: {largest}")


example_list = [4, 9, 2, 10, 3]
summarize(example_list)