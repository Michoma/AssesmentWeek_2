#Favorite Fruits (Nested Loop Challenge)
# Given lists
colors = ["red", "green", "yellow"]
fruits = ["apple", "banana", "pear"]

# Counter for total combinations
count = 0

# Nested for loop
for color in colors:
    for fruit in fruits:
        print(f"{color} : {fruit}")
        count += 1  # Increase count for each combination

# Print total combinations
print(f"Total combinations printed: {count}")
