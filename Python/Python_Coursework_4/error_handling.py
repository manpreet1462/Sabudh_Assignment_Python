# Step 1: Create a custom exception
class NegativeNumberError(Exception):
    """Raised when a negative number is entered."""
    pass


# Step 2: Main program
try:
    # Ask user to enter two numbers
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    # Check for negative numbers
    if num1 < 0 or num2 < 0:
        raise NegativeNumberError("Negative numbers are not allowed!")

    # Perform division
    result = num1 / num2

# Step 3: Handle ZeroDivisionError
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# Step 4: Handle NegativeNumberError
except NegativeNumberError as e:
    print(f"Error: {e}")

# Step 5: Else block (runs only if no error occurs)
else:
    print(f"The result of dividing {num1} by {num2} is: {result}")

# Step 6: Finally block (runs no matter what)
finally:
    print("Program execution completed. Thank you for using this program!")
