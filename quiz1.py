# Age Access Program
age = int(input("Enter your age"))
if age > 18:
    print("Access granted — you receive a complimentary drink!")
elif age >= 16 and age <= 18:
    print("Access granted — enjoy a juice pack!")
elif age < 16:
    print("Access denied — you’re too young!")