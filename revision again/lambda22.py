square=lambda x:x*x
list1=[1,2,3,4,5]
newlist=[]
for item in list1:
    newlist.append(square(item))
print(newlist)