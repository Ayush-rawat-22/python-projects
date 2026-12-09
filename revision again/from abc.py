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
    def __init__(self,length,base):
        self.length=length
        self.base=base
    def area(self):
        return self.length*self.base
class triangle(shapes):
    def __init__(self,base,h): 
        self.base=base
        self.h=h 
    def area(self):              
        return 0.5*self.base*self.h
    
shapes = [
    circle(5),
    rectangle(4, 6),
    triangle(3, 7)
]

for s in shapes:
    print(f"Area: {s.area()}")
