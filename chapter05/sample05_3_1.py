def sortkey(x):
    return x[0] + x[1]

ll = [[3, 5], [1, 2], [4, 3], [2, 4], [5, 1]]

print(sorted(ll, key=sortkey))

