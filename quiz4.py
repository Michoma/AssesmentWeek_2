# Grade Classifier
test_score = int(input("Enter your test score"))
if test_score >= 80 and test_score <= 100:
    print("Excellent")
elif test_score >= 50 and test_score <= 79:
    print("Good")
elif test_score >= 0 and test_score <= 49:
    print("Needs Improvement")
else:
    print("Invalid score entered.")