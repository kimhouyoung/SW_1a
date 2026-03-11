op = input("연산자를 입력하세요 (+ - * /): ")
try:
    a = int(input("숫자 a 입력: "))
    b = int(input("숫자 b 입력: "))
except ValueError:
    print("ERROR: a와 b는 정수형이어야 합니다")
    exit()

if op == "+":
    print("RESULT:", a + b)

elif op == "-":
    print("RESULT:", a - b)

elif op == "*":
    print("RESULT:", a * b)

elif op == "/":
    if b == 0:
        print("ERROR: 0으로 나눌 수 없습니다")
    else:
        print("RESULT:", a / b)

else:
    print("ERROR: 지원하지 않는 연산자")