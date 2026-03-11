op = input("연산자를 입력하세요 (+ - * /): ")
try:
    a = int(input("숫자 a 입력: "))
    b = int(input("숫자 b 입력: "))
except ValueError:
    print("ERROR: a와 b는 정수형이어야 합니다")
    exit()

if op == "+":
    result = a + b
    print("RESULT:", result)
else:
    print("ERROR: 지원하지 않는 연산자")