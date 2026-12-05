                           # Create a class named Product.

class Product:
    product_name = "Laptop"
    product_ID = 101
    
    def __init__(self, price,quantity):
        self.__price = price
        self.__quantity = quantity
    def get_price(self):
        return self.__price
    
    def total_quantity(self):
        return self.__quantity

    def total_price(self):
        return self.__price * self.__quantity
    
getter = Product(8000,2)

print("Product Name: ",getter.product_name)
print("Product ID: ",getter.product_ID)
print("Product Price: ",getter.get_price())
print("Product Quantity: ",getter.total_quantity())
print("Total Price: ",getter.total_price())
