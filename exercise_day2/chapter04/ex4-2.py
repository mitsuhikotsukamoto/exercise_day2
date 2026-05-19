# Q1

i = 1
while i <= 5:
    print(i)
    i += 1

# Q2
data = [1, 2, 3, 2, 4, 2, 5]
while 2 in data:
    data.remove(2)
print(data)

# Q3
n = 1
while n <= 1000:
     n *= 2
print(n)

# Q4
i = 0
while i < 10:
    i += 1
    if i % 3 == 0:
        continue
    else:
        print(i)

