def adminonly(func):
    def wrapper(*args,**kwargs):
        role = kwargs["role"]
        if role== "admin" :
            return func(*args,**kwargs)
        else:
            return("access delied")
    return wrapper
@adminonly
def delete(name,role):
    return (f"{name} deleted")
d=delete("moyo",role="admin")
c=delete("olimba",role="guest")
print(d)
print(c)
