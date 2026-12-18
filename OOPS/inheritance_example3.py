class Hello:
    def __init__(self,name):
        self.name = name
        
    def show(self):
        print(f"name = {self.name}")
        
class Animal(Hello):
    pass

obj = Animal("Rahul")
obj2 = Hello("Lion")
obj.show()
obj2.show()