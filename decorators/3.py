def decorator(func):

    def wrapper():
        print("Before")
        return func()

    return wrapper


@decorator
def add():
    print("Inside")
    return 100


print(add())