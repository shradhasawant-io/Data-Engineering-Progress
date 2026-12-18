class One:
    name = "Ankit"
        
class Two:
    name = "Riya"
            
class Three(Two,One):
    # name = "Anjali"
    pass
        
obj = Three()
print(obj.name)