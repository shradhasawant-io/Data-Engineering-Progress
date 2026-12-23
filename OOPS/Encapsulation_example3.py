class Demo:
    def __init__(self):
        self.name = "Public Member"   #Public
        self._age = 26                 #Protected
        self.__salary = 12000           #Private
        
    def show(self):
        print("Inside the class")
        print("Private Member", self.name)
        print("Protected Member", self._age)
        print("Private Member", self.__salary)
        
obj = Demo()
obj.show()

print(obj.__salary)