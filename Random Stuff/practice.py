
# def add_logging(function):

#     def wrapper():
#         print("Function is starting...")
#         function()
#         print("Function is finished!")

#     return wrapper

# @add_logging
# def greet():
#     print("Hello!")

# # greet = add_logging(greet)
# greet()

# def add_logging(function):

#     def wrapper(*args, **kwargs):
#         print("Function is starting...")

#         result = function(*args, **kwargs)

#         print("Function is finished!")

#         return result

#     return wrapper

# @add_logging
# def greet(name):
#     return f"Hello {name}!"

# print(greet("Alex"))

# def decorator(function):

#     def wrapper():
#         print("Timer Started!")
#         function()
#         print("Timer Ended!")

#     return wrapper

# @decorator
# def calculation():
#     print("The time is x seconds")

# calculation()

# import time
# from functools import wraps

# def timer(function):

#     @wraps(function)
#     def wrapper(*args, **kwargs):
#         start = time.perf_counter()

#         result = function(*args, **kwargs)

#         end = time.perf_counter()

#         print(f"Execution time: {end - start:.6f} seconds")

#         return result

#     return wrapper

# @timer
# def calculation():
#     total = 0

#     for i in range(1_000_000):
#         total += i

#     return total

# print(calculation())


# def get_numbers():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5

# numbers = get_numbers()
# for number in numbers:
#     print(number)