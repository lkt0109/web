score = int(input("점수: "))

if score > 100 or score < 0:
    grade = "ERROR"
elif score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

print(grade)