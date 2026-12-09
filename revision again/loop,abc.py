from abc import ABC,abstractmethod
class shapes(ABC):
    @abstractmethod
    def area(self):
        pass
class circle(shapes):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius*self.radius
class rectangle(shapes):
    def __init__(self,h,b):
        self.h=h
        self.b=b
    def area(self):
        return 0.5*self.h*self.b
class triangle(shapes):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        return self.l*self.b 

shape = [
    circle(5),
    rectangle(4,69),
    triangle(2,89)
]  
total_area=0   
for s in shape: 
    print(f"Area of {s.__class__.__name__}: {s.area()}")
    total_area+= s.area() 
print(total_area)                          