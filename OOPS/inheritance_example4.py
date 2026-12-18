class Hello:
    def __init__(self, name):
        self.name = name
        
    def show(self):
        print(f"Your name is {self.name}")
        
class Practice(Hello):
    def __init__(self,name,age):
        super().__init__(name)
        self.age = age
        
    def show(self):
            print(f"Your name is {self.name} and {self.age}")
            

obj1 = Practice("Ankit",12)
obj2 = Hello("Rishabh")

obj2.show()
obj1.show()