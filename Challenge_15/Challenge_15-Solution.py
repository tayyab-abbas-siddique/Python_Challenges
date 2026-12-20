marks = [85, 67, 32, 90, 45, 28, 76, 55]

# Total marks
print(sum(marks))

# Average marks
print(sum(marks)/len(marks))

# Highest marks
print(max(marks))

# Lower marks
print(min(marks))

# Pass and Fail
pas = 0
fail = 0

for i in marks:
    if i < 50:
        pas += 1
    else:
        fail += 1

print("Pass students:", pas)
print("Fail students:", fail)
