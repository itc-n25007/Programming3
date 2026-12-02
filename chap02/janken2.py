
import random

hands = ["r", "p", "s"]

human_score = 0
computer_score = 0

for i in range(10):
    print(f"\n{i + 1}回目の勝負")

    # コンピュータの手を決める
    computer = random.choice(hands)

    # 人間の手を入力する
    while True:
        human = input("r(グー)、p(パー)、s(チョキ)、q(終了)：")

        if human in hands or human == "q":
            break
        else:
            print("正しく入力してください")

    # ゲーム終了
    if human == "q":
        human_score -= 1
        print("ゲームを終了します")
        break

    # 手を表示
    print(f"あなたの手：{human}")
    print(f"コンピュータの手：{computer}")

    # 勝敗判定
    if human == computer:
        print("あいこです")

    elif (human == "r" and computer == "s") or \
         (human == "p" and computer == "r") or \
         (human == "s" and computer == "p"):
        print("あなたの勝ち！")
        human_score += 1

    else:
        print("コンピュータの勝ち！")
        computer_score += 1

# 最終結果
print("\n===== 最終結果 =====")
print(f"あなたの得点：{human_score}点")
print(f"コンピュータの得点：{computer_score}点")

if human_score > computer_score:
    print("あなたの勝利です！")
elif human_score < computer_score:
    print("コンピュータの勝利です！")
else:
    print("引き分けです！")

