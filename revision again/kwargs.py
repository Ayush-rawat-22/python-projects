def marks(**kwargs):
    print(kwargs)
    for item in kwargs.keys():
        print(f"{item} is {kwargs[item]}")

marks(lodu=84,moli=49,shyam=48,lol=44)