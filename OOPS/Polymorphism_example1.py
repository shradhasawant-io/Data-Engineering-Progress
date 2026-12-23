# Public Access Modifier ---> everyone can access every attribute and also can update everything

class One:
    a = 12
    
    def show1(self):
        print("Hello Everyone from class One")
        
class Two(One):
    def show2(self):
        print(super().a)
        
obj = Two()
obj.show2()