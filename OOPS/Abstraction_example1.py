from abc import ABC, abstractmethod
#ABC ----> a helper class imported from outside

class abstract(ABC):
    #Decorator
    @abstractmethod
    def perimeter(self):
        pass
    
    @abstractmethod
    def area(self):
        pass
    
class Square(abstract):
    def __init__(self,side):
        self.side = side
        
class Circle(abstract):
    def __init__(self,radius):
        self.radius = radius
        
    def perimeter(self):
        print("Perimeter")
        
    def area(self):
        print("Area")
        
obj = Circle(7)