


class Student:

    def __init__(self):
        self.__amount = 150

    def set_amount(self, amount):
        if amount >= 0:
            self.__amount = amount

    def get_amount(self):
        return self.__amount


s1 = Student()

print(s1.get_amount())

s1.set_amount(160)

print(s1.get_amount())
