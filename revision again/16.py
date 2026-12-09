def adminonly(func):

    def wrapper(*args, **kwargs):
        role = kwargs["role"]

        if role == "admin":
            return func(*args, **kwargs)
        else:
            return "Access is denied"

    return wrapper


@adminonly
def delet(name, role):
    print(f"username {name} deleted")


d = delet("moyo", role="admin")
c = delet("olimba", role="guest")
