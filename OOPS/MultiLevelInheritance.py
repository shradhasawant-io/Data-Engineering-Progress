class One:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    #Polymorphism    
    def show(self):
        print(f"Your name is {self.name} and age is {self.age}")
        
class Two:
    def __init__(self,name,age,city):
            super().__init__(name,age)
            self.city = city
            
    #Polymorphism       
    def show(self):
            print(f"Your name is {self.name} , age is {self.age} and city is {self.city}")
            
class Three(Two,One):
    def __init__(self,name,age,city,state):
            super().__init__(name,age,city)
            self.state = state
    
    #Polymorphism ----> A same name having many different forms           
    def show(self):
        print(f"Your name is {self.name} , age is {self.age} , city is {self.city} and state is {self.state}")
        
obj = Three("Isha",12,"Indore","MP")
obj.show()


#Example of multilevel inheritance because name and age will gets initialized in class One then city will get initialized in class Two and then state will get initialized in class Three