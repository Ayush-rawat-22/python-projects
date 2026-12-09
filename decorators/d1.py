def outer():

    def inner():
        print("Inside inner")

    return inner