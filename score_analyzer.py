project_name = "Score Analyzer"
version = 1
minimum_score = 0
maximum_score = 100
passing_score = 60

score = int(input("Enter your score: "))

print(project_name)

if minimum_score <= score <= maximum_score:
    print("Valid score")
    if score >= passing_score:
        print("Passed")
    else:
        print("Failed")
else:
    print("Invalid")
