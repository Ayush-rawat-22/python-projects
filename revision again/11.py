def game(func):
    def wrapper(*args):
        print("attack on enemy started")
        func(*args)
        print("attack on enemy finished")
    return wrapper
@game
def attack(enemy):
    print(f"Attacking {enemy}")


attack("Dragon")    