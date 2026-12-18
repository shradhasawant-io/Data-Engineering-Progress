class One:
    def __init__(self,name):
        self.name = name
        
    def show(self):
        pass
        
class Two(One):
    def show(self):
        return f"Your name is {self.name} class Two"
    
class Three(One):
    def show(self):
        return f"Your name is {self.name} class Three"
    
obj = Three("Ankit")
obj2 = Two("Rishika")
print(obj.show())
print(obj2.show())