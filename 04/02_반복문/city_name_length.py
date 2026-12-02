cities = ['seoul', 'daejeon', 'kimpo', 'suncheon', 'pusan']
cities_len = [5, 7, 5, 8, 5]

max_len = max(cities_len)
min_len = min(cities_len)

print(max_len, min_len)

longcity = []
shorcity = []

for city in cities:
    if len(city) == max_len:
        longcity.append(city)
    elif len(city) == min_len:
        shorcity.append(city)

print(f'Long name ciry: {''.join(longcity)}')
print(f'Short name city: {', '.join(shorcity)}')
