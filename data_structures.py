print("----- LIST OPERATIONS -----")

# Creating a list
numbers = [10, 20, 30, 40]
print("Original List:", numbers)

# Adding element
numbers.append(50)
print("After Append:", numbers)

# Removing element
numbers.remove(20)
print("After Remove:", numbers)

# Accessing elements
print("First element:", numbers[0])

# Loop through list
print("List elements:")
for num in numbers:
    print(num)
