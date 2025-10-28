class Person:
    def __init__(self, height, weight):
        self.height = height
        self.weight = weight

    def printdetails(self):
        print(self.height, self.weight)

class Student(Person):
    def __init__(self, height, weight, age):
        super().__init__(height, weight)
        self.age = age

x = Student(178, 45, 12)
x.printdetails()
print(x.age)
