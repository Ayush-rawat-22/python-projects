def skill(func):

    def wrapper(*args,**kwargs):
        print("skill starts")
        result=func(*args,**kwargs)
        print("finished skill")

        return result
    return wrapper

@skill
def fireball(player,damage):
    print(f"{player} cast fireball")
    return damage*2

@skill
def heal(player,amount):
    print(f"{player} heals")
    return amount +20
damage = fireball("Knight", 50)
health = heal("Knight", 30)

print("Damage:", damage)
print("Health:", health)