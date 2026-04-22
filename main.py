class Logger:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print(f"Calling function {self.func.__name__}")
        result = self.func(*args, **kwargs)
        print(f"Function {self.func.__name__} called with arguments {args} {kwargs}")
        return result

class Calculator:
    def __init__(self):
        pass

    @Logger
    def add(self, x, y):
        return x + y

    @Logger
    def subtract(self, x, y):
        return x - y

    @Logger
    def multiply(self, x, y):
        return x * y

    @Logger
    def divide(self, x, y):
        if y == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return x / y

calc = Calculator()
print(calc.add(5, 3))
print(calc.subtract(10, 4))
print(calc.multiply(7, 2))
print(calc.divide(9, 3))

def register(cls):
    registry = {}
    def wrapper(*args, **kwargs):
        instance = cls(*args, **kwargs)
        registry[instance.__class__.__name__] = instance
        return instance
    return wrapper

@register
class Database:
    def __init__(self, name):
        self.name = name

db = Database("my_database")
print(db.name)

class Singleton:
    _instances = {}
    def __new__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__new__(cls, *args, **kwargs)
        return cls._instances[cls]

class SingletonCalculator(Calculator, Singleton):
    pass

calc1 = SingletonCalculator()
calc2 = SingletonCalculator()
print(calc1 is calc2)

class Meta(type):
    def __new__(meta, name, bases, namespace):
        namespace["__str__"] = lambda self: f"{name} instance"
        return type.__new__(meta, name, bases, namespace)

class MyClass(metaclass=Meta):
    pass

obj = MyClass()
print(obj)