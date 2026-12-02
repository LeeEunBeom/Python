
class Person:

    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname

    def printname(self):
        print(f'{self.lname} {self.fname}')


class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)
        self.graduationyear = year

    def welcome(self):
        print('Hello World')


x = Student('jimi', 'jimi', '2019')
x.printname()
print(x.graduationyear)
x.welcome()


