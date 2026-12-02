icecream = {'Tankboy': [1200, 5],
            'Pollapo': [1200, 7],
            'Ppangppare': [1800, 6],
            'Worldcorn': [1500, 3],
            'Melona': [1000, 10],
            'Heathunting': [1200, 4]}

# Worldcorn의 희망가격은?
print(icecream['Worldcorn'][0])
# Worldcorn의 남은 수량은?
print(icecream['Worldcorn'][1])
# 남은 수량이 7개 남은 제품 이름은 무엇인가?
for k,v in icecream.items():
    # print(k,v[1])
    if v[1]==7:
        print(k)
# 희망 가격이 1200원인 제품의 이름과 남은 수량은?
for k,v in icecream.items():
    if v[0]==1200:
        print(k, v[1])
# 바밤바를 추가한다.(이름: 'babamba', 희망가격: 700, 남은수량: 20)
icecream['babamba'] = [700, 20]
print(icecream)
