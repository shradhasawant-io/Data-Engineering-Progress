class One:
    __a = 12
    
    def __show(self):
        print("Hello All")
        
class Two(One):
    def show2(self):
        # print(super().__a)
        pass
        
obj = Two()
obj.__show()