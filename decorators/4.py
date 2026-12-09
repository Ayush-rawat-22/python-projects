def decorator(func):

    def wrapper(name):
        print("Before")

        func(name)

        print("After")

    return wrapper
@decorator
def greet(name):
    print(f"hello{name}")
greet("rahul")
