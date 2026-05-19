# Q1

def square(a):
    s = (a ** 2)
    return s


print(square(7))

# Q2

def mul(a, *args):
    m = 0
    for m in args:
       a += m
    print(a)
    return


mul(5, 8, 9, 12)


# Q3

def power(a):
    def inner(x):
         return x ** a
    return inner


power3 = power(3)

print(power3(2))


# # Q4
#
# def tasizan(a):
#     m = 0
#     a = input("Please input number")
#     print(m "+" a "=>" m + a)
#
#
#
#



