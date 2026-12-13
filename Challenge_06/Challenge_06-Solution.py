# Create a list of numbers
numbers = [1, 3, 5, 10, 15, 22, 30]

# Initialize the counter
count = 0

# Check every number
for i in numbers:

    # Count numbers divisible by 2
    if i % 2 == 0:
        count += 1

# Display the total number of even numbers
print("Total even numbers:", count)
