import random

score = 5

while True:
    answer = random.randint(1, 10)
    count = 10

    print("数当てゲームを開始します!")

    while count > 0:
        print(f"残り回数:{count}回")
        guess = int(input("1~10の数字を入力してください (終了は0):"))

        if guess == 0:
            break

        if guess == answer:
            print("正解です!")
            score += 10
            count -= 1

        else:
            print("不正解です!")
            score -= 1

        if count == 0:
            print("パーフェクト達成!")
            score += 100
            break

    if guess == 0 or count == 0:
        break

print(f"ゲーム終了!最終スコア:{score}点")
