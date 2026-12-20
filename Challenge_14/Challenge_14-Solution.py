numbers = [12, 45, 7, 89, 23, 56, 89, 34]

# Largest number
print(max(numbers))

# Second largest number
number = sorted(numbers)
number = list(set(number))
print(number[1])