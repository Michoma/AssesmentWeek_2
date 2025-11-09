#Membership Checker

# Create a list of car types
cars = ["jeep", "suv", "sedan"]

# Ask the user to enter a car name
car_name = input("Enter a car name: ").lower()

# Check if the car is in the list
if car_name in cars:
    print("We have that car type!")
else:
    print("Sorry, not available.")
