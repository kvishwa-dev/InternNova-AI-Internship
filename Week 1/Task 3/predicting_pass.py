print("Enter your marks: ", end="")

marks = int(input())

if marks < 40:
    result = "fail"
elif marks >=40 and marks <50:
    result = "P"
elif marks >=50 and marks <60:
    result = "D"
elif marks >=60 and marks <70:
    result = "C"
elif marks >=70 and marks <80:
    result = "B"
elif marks >=80 and marks <90:
    result = "A"
elif marks >=90 and marks <100:
    result = "S"
else:
    result = "S+, Perfect 100 achieved"

print("Your grade is", result)