class calculator :
    def add(self,*number):
        total=0
        for n in number :
            total +=n
        return total
    def subract(self,*number):
        total=0
        for n in number:
            total -=n
        return total
    def multiply(self,*number):
        total =1
        for n in number:
            total *=n
        return total
def safe(operation_obj,*numbers):
    try :
        return operation_obj(*numbers)
    except Exception as e:
        return "enter valide number "
c = calculator()
print(c.add(10,4704,69))
print(c.multiply(69,84,91))
print(safe(c.add,10,11,1))
