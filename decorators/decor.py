def decorator(func):
    def wrapper():
        print("i about to print the hello")
        func()
        print("i have printed hello")
        return wrapper




def say_hello():
    print("hello")

    f = decorator(say_hello)
    print(f)