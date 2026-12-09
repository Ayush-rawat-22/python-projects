from time import time

def decorator(func):
    def wrapper(n):
        start = time()              # start timer
        result = func(n)            # run the function
        end = time()                # end timer
        print(f"Time taken: {end - start:.6f} seconds")
        return result               # return the function’s result
    return wrapper

@decorator
def sum(n):
    total = 0
    for i in range(1, n+1):
        total += i
    return total

print(sum(100))
