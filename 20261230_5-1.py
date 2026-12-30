import random

age = int(input("나이: "))

if age >= 16:
    print("야간 대여 가능")
    print("보너스 이벤트")
    coin = random.choice(["앞면", "뒷면"])
    print("동전 결과: ", coin)
    if coin == "앞면":
        print("당첨.")
        fee = 0
    else:
        print("꽝")
        fee = 1000
    if fee == 0:
        print("대여료: 무료")
    else:
        print("대여료: ", fee, "원")

elif age >= 10 and age <= 15:
    isP = input()
    if isP == "o":
        print("야간 대여 가능")
    else:
        print("야간 대여 불가")

else: 
    print("야간 대여 불가")
