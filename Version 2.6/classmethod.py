#This is a decorator that transforms a method into a class method.
def classmethod(func):
    def wrapper(cls, *args, **kwargs):
        return func(cls, *args, **kwargs)
    return wrapper  

# Example usage:
class MyClass:
    @classmethod
    def my_class_method(cls, value):
        return f"Called class method with value: {value} from {cls.__name__}"       
    

# Testing the class method
result = MyClass.my_class_method("Hello")   
print(result)  # Output: Called class method with value: Hello from MyClass