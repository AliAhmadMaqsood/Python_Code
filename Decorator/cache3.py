                   # Cache Decorator with *args and **kwargs
import time
  
def cache3(func):
    cache_value = {}
    def wrapper(*args, **kwargs):
        if args in cache_value:
                    return cache_value[args]
        args_value = ', '.join(str(arg) for arg in args)
        kwargs_value = ', '.join(f"{k}={v}" for k, v in kwargs.
        items())
        
        print(f"calling: {func.__name__} with args {args_value} and kwargs {kwargs_value}")
        result = func(*args, **kwargs)
        cache_value[args] = result
        return result
    
    
    return wrapper

@cache3
def student_info(name,age):
    time.sleep(2)
    return f"My name is {name}\n I am {age} year old"

print(student_info("Ali", 18))
print(student_info(name="Ali", age=18))
# print(student_info("Ali", 18))
# print(student_info("Ahmad", 20))
# print(student_info("Ahmad", 20))
