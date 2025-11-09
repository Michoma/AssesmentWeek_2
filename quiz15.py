#Nested data lookup 
# Given dictionary
myFamily = {
    "father": {"name": "John", "year": 1985},
    "mother": {"name": "Jane", "year": 1990}
}

# Ask the user to choose a family member
member = input("Enter 'father' or 'mother': ").strip().lower()

# Check and print the details
if member in myFamily:
    print(f"Name: {myFamily[member]['name']}, Birth Year: {myFamily[member]['year']}")
else:
    print("Family member not found.")
