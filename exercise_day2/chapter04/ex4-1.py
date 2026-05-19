number = 7
if 1 == number % 2:
    print("奇数")
else:
    print("偶数")


score = 85

if score >= 90:
    print("S")
elif score >= 80:
    print ("A")
elif score >= 70:
    print("B")
else:
    print("C")


d = {"height":130, "age":9}
if d["height"] >= 120 and d["age"] >= 10:
    print("乗車可能")
else:
    print("乗車不可")


x = 50
if 0 < x < 100:
    print("範囲内です")


is_member = True
purchase_amount = 5000
if is_member == True:
    if purchase_amount >= 3000:
        print("送料無料")
    else:
        print("購入金額が3000円以上なら”送料無料”、そうでないなら”送料”500円”")
else:
    print("非会員は送料1000円")

