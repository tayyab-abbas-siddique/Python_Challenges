# Input
numbers = [12, 7, 45, 8, 23, 56, 91, 34, 10]

# Setting up counters
even = 0
odd = 0

for i in numbers:
    # Checking for even
    if i % 2 == 0:
        even += 1git
    # Checking for odd 
    else:
        odd += 1


print("Even numbers:", even)
print("Odd numbers:", odd)
