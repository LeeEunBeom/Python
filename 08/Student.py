
from Person import Person

class Student(Person):

    def study(self):
        print('열공열공...')

lee = Student()
print(lee.legs)
lee.talk()

kim = Student()
print(kim.nose)
kim.sleep()
kim.study()