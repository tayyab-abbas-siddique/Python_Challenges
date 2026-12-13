# Create a list of numbers
numbers = [12, 45, 7, 89, 23, 56]

# Assume the first number is the largest
largest = numbers[0]

# Check every number in the list
for i in numbers:

    # Update largest if a bigger number is found
    if i > largest:
        largest = i

# Display the largest number
print("Largest number:", largest)
