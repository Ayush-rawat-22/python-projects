def skill(func):

    def wrapper(*args,**kwargs):
        print("start skills")

        result=func(*args,**kwargs)
        print("finished skills")

        return result
    return wrapper

@skill
def fireball(player,damage):
    print(f"{player} casts fire")
    return damage*2

@skill
def criticalhit(player,damage,multiplier):
    print(f"{player} cricital")
    return damage*multiplier

c=criticalhit("Knight", 50, multiplier=4)
d=fireball("knight",50)
print("fireball",d)
print("critical",c)