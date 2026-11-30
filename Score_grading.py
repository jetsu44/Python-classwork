user_input = input("Enter score in format: [score1, score2, score3, ...]: ")

scores = eval(user_input)

for score in scores:
     if score >= 90:
        grade = "A"
     elif 80 <= score <= 89:
        grade = "B"
     elif 70 <= score <= 79:
        grade = "C"
     elif 60 <= score <= 69:
        grade = "D"
     else:
        grade = "F"

     print(f"Score: {score:.1f}, Grade: {grade}")
