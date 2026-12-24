def decorate(func):
    def wrapper():
        print("Before function hello")
        func()
        print("After function hello")
    return wrapper

@decorate
def hello():
    print("Hello Everyone")
    
hello()