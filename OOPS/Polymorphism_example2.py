# Private Access Modifier ---> everyone cannot access every attribute and also can update everything

class One:
    _a = 12
    b = 11
    
    def show(self):
        print(f"Hello Everyone from class One")
        
class Two(One):
    def show(self):
        print(super())
        
obj = One()
# obj._a = 15
print(obj.b)