def func_sum():
    sum_X = 0
    for i in score_X:
        sum_X += i
    print("合計点は" + str(sum_X) + "点です")

score_B = [82, 71, 88]
score_X = score_B
func_sum()
