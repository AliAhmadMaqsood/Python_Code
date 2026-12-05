import time

def cache2(func):
    cache_value = {}
    print(cache_value)
    def wrapper(*args):
        
        if args in cache_value:
            return cache_value[args]
        result = func(*args)
        cache_value[args] = result
        
        
        return result      
    return wrapper
@cache2
def multiply(p1,p2):
    time.sleep(2)
    return p1 * p2

print(multiply(2, 4))
print(multiply(2, 6))
print(multiply(2, 4))
print(multiply(5, 5))
print(multiply(2, 6))

