def decorate(func):
    def wrapper(a,b):
        print("The addition to your numbers are ")
        func(12,12)
        print("End")
    return wrapper

@decorate
def addition(a,b):
    print(f"Your total is {a + b}")
    
addition(12,12)