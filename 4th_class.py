"""name = "Isabel"
height = 2.445666
s = "Name: {1: .2f}, height: {0}".format(name, height)
s1 = "Name: {0}, height: {1: .2f}".format(name, height)
print(s)
print(s1)"""


"""F = float(input("Enter anumber: "))
C = float(input("Enter anumber: "))

C1 = (F - 32) * 5 / 9
F1 = (C * 9 / 5) + 32

print(f"{F} degrees Fahrenheit is equal to {C1:.2f} degrees Celsius.")
print(f"{C} degrees Celsius is equal to {F1:.2f} degrees Fahrenheit.")"""



"""temperature = input("Enter temperature: ")
#fahrenheit = float(input("Enter fahrenheit: "))

if temperature.startswith("C"):
    celsius = float(temperature[1:])
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius} degrees Celsius is equal to {fahrenheit:.2f} degrees Fahrenheit.")   

elif temperature.startswith("F"):
    fahrenheit = float(temperature[1:])
    celsius = (fahrenheit - 32) * 5 / 9
    print(f"{fahrenheit} degrees Fahrenheit is equal to {celsius:.2f} degrees Celsius.")
    
else:
    print("Invalid input. Please enter 'C' for Celsius or 'F' for Fahrenheit.")"""






"""temperature = input("Enter temperature (e.g., F51 or C11): ")

# Check if the input starts with F or C
if temperature.startswith("F") or temperature.startswith("C"):

    # Extract the temperature value
    value = temperature[1:]

    # Check whether the remaining input is a number
    if value.replace(".", "", 1).isdigit():

        value = float(value)

        # Fahrenheit to Celsius
        if temperature.startswith("F"):
            celsius = (value - 32) * 5 / 9

            print(f"{temperature} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")

        # Celsius to Fahrenheit
        elif temperature.startswith("C"):
            fahrenheit = (value * 9 / 5) + 32

            print(f"{temperature} degrees Celsius is converted to {fahrenheit:.2f} degrees Fahrenheit")

    else:
        print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")

else:
    print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")"""



"""strings = ["Hello", "World", "Python"]

print(" ".join(strings))  # Output: Hello World Python
print(", ".join(strings))  # Output: Hello, World, Python
print("\n".join(strings))  # Output: Hello

print('-'.join(strings))  # Output: Hello-World-Python
print(''.join(strings))  # Output: HelloWorldPython"""

"""L = [1, 2, 2, 3]
L2 = [4, 5]

L.append(4)
last_item = L.pop()
index = L.index(2) # Output: [1, 2, 2, 3, 4]
count = L.count(2) # Output: 2
L.extend(L2) # Output: [1, 2, 2, 3, 4, 4, 5]
combined_list = L + L2 # Output: [1, 2, 2, 3, 4, 4, 5]

L.insert(1, 2)
L.remove(2)
L.pop(2)"""

bird_counts = {'kea': 42, 'weka':14, 'kiwi': 56}
bird_counts.get('kea')  # Output: 42


