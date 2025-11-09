# Admission Fee Calculator
age = int(input("Enter your age"))

user_name =input("Enter your name")
if age < 12:
    print(f"{user_name} pays 100KES for admission ")
elif age >= 12 and age <= 18 :
    print(f"{user_name} pays 200KES for admission ")
elif age > 18:
    print(f"{user_name} pays 300KES for admission ")

