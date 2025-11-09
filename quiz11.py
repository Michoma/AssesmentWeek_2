# Dictionary Access Validation
# Given user profile
user_profile = {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "verified": False
}

# Ask the user for verification status
response = input("Has the user verified their account? (yes/no): ").strip().lower()

if response == "yes":
    user_profile["verified"] = True
    print("Updated user profile:", user_profile)
else:
    print("Verification pending.")
