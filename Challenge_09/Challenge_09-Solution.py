# Define a function that accepts two numbers
def calculate(a, b):

    # Perform three mathematical operations
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    # Return all three results
    return addition, subtraction, multiplication


# Call the function and store its results
add, sub, mul = calculate(10, 5)

# Display the results
print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)
