j = "461108-1020626"
print(j)

first = ((int(j[0])*2) +
         (int(j[1])*3) +
         (int(j[2])*4) +
         (int(j[3])*5) +
         (int(j[4])*6) +
         (int(j[5])*7) +
         (int(j[7])*8) +
         (int(j[8])*9) +
         (int(j[9])*2) +
         (int(j[10])*3) +
         (int(j[11])*4) +
         (int(j[12])*5)
         )
print(f'1차 계산: {first}')

second = first%11
print(f'2차 계산: {second}')

third = 11-second
print(f'3차 계산: {third}')

if third == int(j[13]):
    print('유효하다.')
else:
    print('유효하지 않다.')
