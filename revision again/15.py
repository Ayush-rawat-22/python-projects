def marks(**kwargs):
    print("Dictionary formed:", kwargs)
    for key, value in kwargs.items():
        print(f"Student {key} has marks {value}")

marks(lodu=83, jdj=39, lol=99)
