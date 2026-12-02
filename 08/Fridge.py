#!/usr/bin/python3

class Fridge:
    isOpened = False
    foods = []

    def open(self):
        self.isOpened = True
        print('[  INFO  ] 냉장고 문이 열렸습니다')

    def put(self, thing):
        if self.isOpened:
            self.foods.append(thing)
            print(f'[  INFO  ] 냉장고에 {thing} 넣었습니다.')
        else:
            print('[  INFO  ] 냉장고 문이 닫혀 있습니다.')

    def close(self):
        self.isOpened = False
        print('[  INFO  ] 문을 닫았습니다.')

class Food:
    pass