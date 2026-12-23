class One:
    __a = 12
    
    def show(self):
        print(One.__a)
        
obj = One()
obj.show()

# This is how we can access a private attribute of a class