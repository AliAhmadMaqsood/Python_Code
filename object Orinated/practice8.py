
                           # Create a class Inheritance

class Animal:
    
    def __init__(self, eat):
        self.__eat = eat
    def get_eat(self):
        return self.__eat
    
class Dog(Animal):
    def __init__(self, eat,bark):
        super().__init__(eat)
        self.__bark = bark
    def get_bark(self):
        return self.__bark
    
d1 = Dog("Animal is eating","Dog is Barking")

print(d1.get_eat())
print(d1.get_bark())

