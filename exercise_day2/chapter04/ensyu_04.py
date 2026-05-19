# Q1

prob = 80
money = 5000

if prob >= 80:
    print("天気が悪いので今日は家で過ごしましょう")
elif prob >= 40 and money >= 5000:
    print("雨が降りそうなので今日は映画を見に行きましょう")
elif prob < 40 and money >= 5000:
    print("天気がいいので今日は遠出しましょう")
else:
    print("今日は近場で遊びましょう")


# Q2

i = 1
s = 0
while i <= 100:
    if i % 2 == 1:
        s += i
    i += 1
print(s)


# Q3

i = 1
s = 0
for i in range(1,101):
    if i % 2 == 1:
        s += i
print(s)


# Q4

l = [i for i in range(1, 11) if i % 2 == 0]
print(l)

# l = [n for n in range(1, 11) if n ** 2 >= 10]
# print(l)


