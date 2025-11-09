# Collection Sorter
import random

# Create a list of 7 random integers between 1 and 20
numbers = [random.randint(1, 20) for _ in range(7)]

print("Generated numbers:", numbers)

# Counter for numbers greater than 10
count = 0

# Loop through the list
for num in numbers:
    if num <= 10:
        continue  # Skip numbers less than or equal to 10
    print(num)  # Print numbers greater than 10
    count += 1  # Count how many are greater than 10

# After the loop
print(f"Total numbers greater than 10: {count}")
