def print_highest_mark(marks):
    print(max(marks))

def highest_mark(marks):
    return(max(marks))

marks = [78, 92, 85]

print_highest_mark(marks)
top= highest_mark(marks)
print(top + 5)

s = "Hello World"
print(s.capitalize())

name = input("Enter your first name and last name: ")

space = name.find(" ")

first_name = name[:space]
last_name = name[space + 1:]

first_name = first_name.capitalize()
last_name = last_name.capitalize()

print("Hi", first_name, last_name)
print("Hi",first_name)

    