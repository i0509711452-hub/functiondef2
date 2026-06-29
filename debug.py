# scores=[82,91,76,88]
# for score in scores:
#     if scores>=80:
#         print("passed")

items=[12,"6","wrong",0]
try:
    position=int(input("choose position: "))
except ValueError:
    print("error! input is not a number")
try:
    value= items[position]

    result= 60/int(value)
except ValueError:
    print("error! input is not a number")
except ZeroDivisionError:
    print("error! canot divide by zero")
except IndexError:
    print("error! your index out of range")






print(result)
