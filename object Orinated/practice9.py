class Vehicle:
    def __init__(self,brand):
        self.__brand= brand
                
    def display_brand(self):
        return  self.__brand
    
class Car(Vehicle):
    def __init__(self,brand,model,color):
        super().__init__(brand)
        self.__model = model
        self.__color = color
        
    def get_model(self):
        return self.__model
    
    def display_color(self):
        return self.__color
    
car1 = Car("Toyota",2024,"Black")

print("Brand:",car1.display_brand())
print("Model:",car1.get_model())
print("Color:",car1.display_color())


    