menu = """
    1. add
    2. del
    3. list
    4. quit
"""

def add():
    print('[  INFO  ] ADD')

def delete():
    print('[  INFO  ] DEL')

def list():
    print('[  INFO  ] LIST')

while True:
    print(menu)
    num = int(input("Enter your number?: "))
    if num == 1:
        add()
    elif num == 2:
        delete()
    elif num == 3:
        list()
    elif num == 4:
        break
    else:
        print('[  INFO  ] 없는 CMD 입니다.')