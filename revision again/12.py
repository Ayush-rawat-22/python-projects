def game_log(func):

    def wrapper(*args):
        print(" Attack started")

        result = func(*args)

        print(" Attack finished")

        return result

    return wrapper


@game_log
def attack(enemy):
    print(f"Attacking {enemy}")
    return 50


damage = attack("Dragon")

print("Damage:", damage)