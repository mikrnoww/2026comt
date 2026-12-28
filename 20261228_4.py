#T 익스프레스
height = int(input())
if height >= 135:
  print("이용 가능")
else:
  print("이용 불가")



#홀수짝수
n = int(input())
if n % 2 == 0:
  print("짝수")
else:
  print("홀수")



#구구단
b = 1
a = int(input())
while b < 10:
  c = a * b
  print(str(a) + "곱하기" + str(b) + "는" + str(c))
  b = b + 1
print("종료")



#누적합
total = 0
n = 1
while total < 100:
  total = total + 1
  n = n + 1
print(total)



#정수 n을 입력받아 1부터 n까지의 홀수를 한 줄씩 출력하기
a = int(input())
for b in range(1, a + 1, 1):
  c = b % 2
  if c == 1:
    print(b)



#정수 n과 k를 입력받아 1부터 n까지 중의 k의 배수 개수 출력하기
n = int(input())
k = int(input())
count = 0
for i in range(1, n + 1, 1):
  if i % k == 0:
    count = count + 1
print(count)
