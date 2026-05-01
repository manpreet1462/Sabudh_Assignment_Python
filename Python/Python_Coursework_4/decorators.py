import time 

# 1️ Uppercase Decorator
# This decorator will take another function and change its output to uppercase.
def uppercase_decorator(func):
    def wrapper(name):
        # Call the original function
        result = func(name)
        # Change the result to uppercase
        return result.upper()
    return wrapper


# 2️ Simple Function to Use with Decorator
def say_hello(name):
    return f"Hello, {name}"


# Apply the decorator manually
greet = uppercase_decorator(say_hello)

# Test the new function
print(greet("Manpreet"))  


# 3️ Timing Decorator
# This decorator will check how much time a function takes to run.
def timing_decorator(func):
    def wrapper(name):
        start_time = time.time()  
        result = func(name)
        end_time = time.time()    
        print(f"Time taken: {end_time - start_time:.6f} seconds")
        return result
    return wrapper


# Apply timing decorator to the greet function
timed_greet = timing_decorator(greet)

# Test the timed_greet function
print(timed_greet("Singh"))


# 4 Logging Decorator
# This decorator will print the function name, its arguments,
# and the result every time it’s called.
def logging_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        print(f"Arguments: {args}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        print("-----------------------------")
        return result
    return wrapper


# 5️ Math Class with Decorated Methods
class Math:
    @logging_decorator
    def add(self, a, b):
        return a + b

    @logging_decorator
    def subtract(self, a, b):
        return a - b


# Create object of Math class
math_obj = Math()

# Test the methods
math_obj.add(5, 3)
math_obj.subtract(10, 4)
