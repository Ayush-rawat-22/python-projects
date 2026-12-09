def greater(x):
    if x>9:
        return True
    else:
        return False
a= [1,2,3939,3993,1,3,4,6,79300,0,3]

b= list(filter(greater,a))
print(a)
print(b)