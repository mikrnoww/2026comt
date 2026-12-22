//주문량 계산기
people = int(input("참석자의 수를 입력하시오: "))

chicken = people * 1
beer = people * 2
cake = people * 4

print()
print("치킨의 수: {} ".format(chicken))
print("맥주의 수: {} ".format(beer))
print("케익의 수: {} ".format(cake))

//BMI 계산기
weight = float(input("체중(kg) 입력>> "))
height = float(input("키(cm) 입력>> ")) / 100

bmi = weight / (height * height)

print("BMI : {}".format(bmi))

//도형의 넓이
top = float(input("윗변 입력>> "))
bottom = float(input("아랫변 입력>> "))
height = float(input("높이 입력>> "))
          
square = top ** 2
rectangle = top * bottom
triangle = bottom * height / 2
parallelogram = bottom * height
trapezoid = height * (top + bottom) / 2
box = 2 * top * bottom + 2 * top * height + 2* bottom * height
cube = 6 * top ** 2
ring = 3.14 * (height ** 2 - top**2)
               
print("Square의 한변의 길이는 {}이고, 넓이는 {}".format(top, square))
print("Rectangle의 가로 {}, 세로 {}이고, 넓이는 {}".format(top, bottom, rectangle))
print("Triangle의 밑변 {}, 높이 {}이고, 넓이는 {}".format(bottom, height, triangle))
print("Parallenlogram의 밑변 {}, 높이 {}이고, 넓이는 {}".format(bottom, height, parallelogram))
print("Trapezoid의 윗변 {}, 아랫변 {}, 높이 {}이고, 넓이는 {}".format(top, bottom, height, trapezoid))
print("Rectangular Box의 세 변 {}, {}, {}이고, 겉넓이는 {}".format(top, bottom, height, box))
print("Cube의 한변의 길이는 {}이고, 겉넓이는 {}".format(top, cube))
print("Circular Ring의 바깥 반지름 {}, 안쪽 반지름 {}이고, 넓이는 {}".format(height, top, ring))

