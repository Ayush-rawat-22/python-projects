def decorator(func):
    def wrapper():
        print("I will be good")
        func()   # call the function properly
        print("I am the best")
    return wrapper   # return wrapper from decorator, not inside wrapper

def say():
    print("hello")

f = decorator(say)   # pass function, not function call
f()   # run the decorated function
 