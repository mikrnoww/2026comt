import random
 
start = int(input("시작하려면 500원을 투입하세요: "))
while start != 500:
    start = int(input("시작하려면 500원을 투입하세요: "))

hit = 0
homerun = 0

for i in range(1, 6):
    pitch = random.randint(1, 9)
    swing = int(input(f"{i}회 스윙 위치(1~9)를 입력하세요: "))
    while swing < 1 or swing > 9:
        swing = int(input(f"{i}회 스윙 위치(1~9)를 입력하세요: "))
    
    print(f"투구 위치는 {pitch}이다, 스윙 위치는 {swing}이다.")
    
    if pitch == swing:
        print("홈런이다.")
        homerun = homerun + 1
    elif pitch == swing + 1 or pitch == swing - 1:
        print("안타이다.")
        hit = hit + 1
    else:
        print("헛스윙이다.")
            
print(f"게임 종료 안타 개수는 {hit}개이다, 홈런 개수는 {homerun}개이다.")
