                           # Create a class Inheritance

class Person:
    
    def __init__(self, name):
        self.__name = name
    def get_name(self):
        return self.__name
    
class Student(Person):
    def __init__(self, name,roll_number):
        super().__init__(name)
        self.__roll_number = roll_number
    def get_roll_number(self):
        return self.__roll_number
    
student = Student("Ahmad",25)

print("Name:",student.get_name())
print("Roll Number:",student.get_roll_number())
