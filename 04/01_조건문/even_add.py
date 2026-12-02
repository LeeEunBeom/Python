num1 = int(input('입력1 : '))
num2 = int(input('입력2 : '))
# num1 = 10
# num2 = 7
# print(num1, num2)

if num1 >= num2:
    print(f'큰 수: {num1}')
    if num1 % 2 == 0:
        print(f'짝홀수: even number')
    else:
        print(f'짝홀수: odd number')
else:
    print(f'큰 수: {num2}')
    if num2 % 2 == 0:
        print(f'짝홀수: even number')
    else:
        print(f'짝홀수: odd number')