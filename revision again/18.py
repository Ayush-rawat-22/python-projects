def admin_only(func):
    def wrapper(*args,**kwargs):

        role=kwargs["role"]
        if role== "admin":
            return func(*args,**kwargs)
        else:
            return ("access denied")
    return wrapper

@admin_only
def delete_user(name, role):
    return f"{name} deleted"


@admin_only
def change_password(name, role):
    return f"{name}'s password changed"


@admin_only
def ban_user(name, role):
    return f"{name} banned"

d=delete_user("alice",role="admin")
c=change_password("roshan",role="romance")
b=ban_user("donald trump",role="president")
print(c)
print(d)
print(b)