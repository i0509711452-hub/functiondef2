# 1
def show_all(*args):
    for arg in args:
        print(arg)
show_all("radio","map","flashlight")
# 2
def show_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
show_profile(name="Agent X", level=7, active=True)
# 3
def power(base, exponent=2):
    print(base**exponent)
power(3)
power(3, 3)
power(exponent=4, base=2)