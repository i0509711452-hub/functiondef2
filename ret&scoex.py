# Question 1
# will be printed 8,10. because the firs print refers to score of function and secend print refers to "score" of parameter.
# score in function not overwrit  because the parameter out side  the function it is premative.

# Question 2
# sky,40,agent,2 בגלל שאנחנו מדפיסים מה שבתוך הפונקציבה ואחר כך אנו מדפיסים מה שמחוץ לפונקיה.

# 1
def robot_move(meter):
    return meter*100
centimeters=robot_move(100)
def format_robot(centimeters):
    return f'Robot moved {centimeters} centimeters.'
centimeters=robot_move(100)
print(format_robot(centimeters))

# 2
def price_with_delivery (price):
    return price+10
def double_price (new_price):
    return new_price*2
orginal_price=50
print(double_price(price_with_delivery(orginal_price)))

# 3












