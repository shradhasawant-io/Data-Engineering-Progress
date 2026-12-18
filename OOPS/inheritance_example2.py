class Hello:
    a = 9
    def hello(self):
        print("Hello Method")
        
class Practice(Hello):
    print("Practice class")
    
obj = Practice()
print(obj.a)
print(obj.hello()) #Whenever you prints a function , it prints none




# OUTPUT: In your example, Practice class prints because it is directly inside the class body, not because you created an object
# Practice class
# 9
# Hello Method
# Because print() directly inside class	----> When the class is defined
# print() inside a method ----> When the method is called
# print() inside __init__()	----> When an object is created