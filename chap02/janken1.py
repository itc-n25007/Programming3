import random

win = 0
lose = 0
draw = 0

hands = ["r", "p", "s"]

while True:
    print(f"勝ち:{win}回 負け:{lose}回 あいこ:{draw}回")

    # プレイヤー
    while True:
        player = input("r(グー)、p(パー)、s(チョキ)、q(終了):")

        if player == "q":
            break
        elif player in hands:
            break
        else:
            print("r、p、s、qのいずれかを入力してください")

    # qが入力されたらゲーム終了
    if player == "q":
        break

    # プレイヤーの手を表示
    print(f"あなたの手:{player}")

    # コンピュータの手をランダムに決める
    computer = random.choice(hands)
    print(f"コンピュータの手:{computer}")

    # 勝ち・負け・あいこの判定
    if player == computer:
        print("あいこ!")
        draw += 1

    elif (player == "r" and computer == "s") or \
         (player == "p" and computer == "r") or \
         (player == "s" and computer == "p"):
        print("あなたの勝ち!")
        win += 1

    else:
        print("あなたの負け!")
        lose += 1

print("ゲーム終了!")
print(f"最終結果:勝ち {win}回、負け {lose}回、 あいこ {draw}回")
