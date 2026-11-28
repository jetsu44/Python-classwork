a = int(input("Enter a number:")) #takes input from the user
b = int(input("Enter a number:")) #takes input from the user

sum = a + b 
product = a * b

print(f"The total", "number", "is", sum,".") #prints the both sum of a and b
print(f"The total number is: {product}") #prints the both product of a and b


if a <= b:
    print("b is greater than a")
elif a == b:
    print("a is eqal to b")
else:
    print("print a is greater than b")




#BMI =weight (kg)/height(m)


weight = float(input("Enter your weight in kg:"))
height = float(input("Enter your Height in meter:"))
#kg = float(input("Enter a number:"))
#m = float(input("Enter a number:"))


BMI =weight/height**2

print(f"The Bmi is: {BMI}")