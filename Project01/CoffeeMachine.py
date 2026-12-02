coffee_price=300
coffee_stock=5
while True:
    if coffee_stock == 0:
        print('[ INFO ] 커피가 다 떨어졌습니다.')
        print('[ INFO ] 자판기를 종료합니다')
        break

    money = int(input("[ INFO ] 돈을 넣어주세요: "))
    count = int(input("[ INFO ] 원하는 수량을 입력해주세요: "))
    total = count * coffee_price

    if coffee_stock < count:
        print("[ FAIL ] 커피 수량이 부족합니다")
        print(f"[ INFO ] 남은 커피의 양은 {coffee_stock}입니다")
        break

    if money == total:
        print(f"[  OK  ] 커피가 {count}잔 나왔습니다")
        coffee_stock -= count
        print(f"[ INFO ] 남은 커피의 양은 {coffee_stock}입니다")
    elif money >= total:
        change = money - total
        print(f"[ INFO ] 거스름돈: {change}원")
        print(f"[  OK  ] 커피가 {count}잔 나왔습니다.")
        coffee_stock -= count
        print(f"[ INFO ] 남은 커피의 양은 {coffee_stock}입니다")
    else:
        print("[ FAIL ] 돈이 부족합니다.")
        print(f"[ INFO ] 남은 커피의 양은 {coffee_stock}잔 입니다")

