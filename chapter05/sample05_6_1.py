def func2(l):
    return (l[1] + l[2])
try:
    func2([1, 2])

except ZeroDivisionError as ex:
    print("ZeroDivision error occured")

except IndexError as ex:
    print("Index Error")

print("test")
