class Feature:
    def __init__(self,a,b,c):
        # print(__init__())
        self.a = a
        self.b = b
        self.c = c
    
    def show(self):
        print(f"Your object details are {self.a},{self.b},{self.c}")
result = Feature(1,2,3)
print(result)

result.show()