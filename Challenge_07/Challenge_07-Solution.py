# Create a list of numbers
numbers = [12, 5, 8, 21, 30, 17, 44, 9]

# Create two empty lists
even = []
odd = []

# Check every number
for i in numbers:

    # Put even numbers into the even list
    if i % 2 == 0:
        even.append(i)

    # Put odd numbers into the odd list
    else:
        odd.append(i)

# Display both lists
print("Even numbers:", even)
print("Odd numbers:", odd)
