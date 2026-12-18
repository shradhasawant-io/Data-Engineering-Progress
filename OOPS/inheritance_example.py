class Feature:
    a = "12"
    
    @staticmethod
    def hello() -> int :
        print("Class Feature")
        return 2.0
    
class Feature2(Feature):
    def __int__(): 
        print("Class Feature2")