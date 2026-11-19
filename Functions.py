                           # square a number

def square(number):
    return number ** 2
    
result = square(3)

print(result)


                          # Sum two numbers
                          
def add(num_one,num_two):
  return num_one + num_two

print(add(2,3))

                        # Multiply two numbers
                        
def multiply(value1,value2):
    return value1 * value2

print(multiply(3,5))
print(multiply('A',5))

                       # CirCumstance and radius will Calcuate
# import math       
                
def circle_states(radius):
    # or return math.pi * radius ** 2
    area = 3.14 * radius ** 2
    circumference = 2 * 3.14 * radius
    return area , circumference
    
    
a,c = circle_states(8)
print("Area: " , a , "\n" "Circumference: " , c)

                    # Greeting
                    
def greet(name = "AliAhmad"):
    return "Hello " + name + "!"

print(greet("World"))

                          # Lamda Function 
                          
cube = lambda x:x ** 3

print(cube(6))

                          # arg Function
                          
def sum_all(*args):
    print(*args)
    for i in args:
        print(i * 2)
    return sum(args)

print(sum_all(1,2,3))

                        # kwargs
                        
def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}")
        
print_kwargs(name="AliAhmad")
print_kwargs(name="AliAhmad")
print_kwargs(name="AliAhmad")

                       # Even generator 
                       
def even_generator(limit):
    yield from range(2, limit + 1, 2)

for num in even_generator(10):
    print(num)
    
                     # recuring factioral function
                     

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(3))
