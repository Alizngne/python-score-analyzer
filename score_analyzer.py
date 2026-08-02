project_name = "Score Analyzer"
version = 1
minimum_score = 0
score = 85
maximum_score = 100

print(project_name)
print(version)
print(minimum_score)
print(maximum_score)

if minimum_score <= score <= maximum_score:
    print("Valid score")
else:
    print("Invalid")
