# Type Identifier
# Ask the user to input any value
user_input = input("Enter any value: ")

# Print the raw input
print("Raw input:", user_input)

# Determine the data type
if user_input.isdigit():
    # If the input contains only digits, treat it as int
    value = int(user_input)
elif user_input.replace('.', '', 1).isdigit() and user_input.count('.') < 2:
    # If it’s a number with a single decimal point, treat as float
    value = float(user_input)
else:
    # Otherwise, treat it as string
    value = user_input

# Print the data type using isinstance
if isinstance(value, int):
    print("Data type: int")
elif isinstance(value, float):
    print("Data type: float")
elif isinstance(value, str):
    print("Data type: str")
