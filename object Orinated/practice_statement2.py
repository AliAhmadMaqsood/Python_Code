              # Create a class named Car
               
class Car:
    def __init__(self, brand, model, color):
        self.__brand = brand
        self.__model = model
        self.__color = color
        
    def get_brand(self):
        return f"My Car brand is {self.__brand}"
    
    def get_model(self):
        return f"My Car model is {self.__model}"
    
    def get_color(self):
        return f"My Car color is {self.__color}"
        
    
car1 = Car("Toyota" , 2024 , "Black")
print(car1.get_brand())
print(car1.get_model())
print(car1.get_color())
   
                # OR
           
# class Car:
#     def __init__(self, brand, model, color):
#         self.brand = brand
#         self.model = model
#         self.color = color

# car1 = Car("Toyota", 2024, "Black")

# print(car1.brand)
# print(car1.model)
# print(car1.color)