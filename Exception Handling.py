try:
    number = int(input("Enter a number: "))
    result = 10 / number
    print("Result:", result)
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")
except ValueError:
    print("Error: Please enter a valid number.")
finally:
    print("This block always runs (cleanup, closing files, etc.)")




class NegativeNumberError(Exception):
    """Custom exception for negative numbers"""
    pass

def square_root(x):
    if x < 0:
        raise NegativeNumberError("Negative numbers are not allowed!")
    return x ** 0.5

try:
    print(square_root(-9))
except NegativeNumberError as e:
    print("Custom Error Caught:", e)
