"""data = open("junk.txt")
for line in data:
    print(line[0:-1])
data.close()

data = open("junk.txt")
lines = data.readlines()
for line in lines:
    print(line[0:-1])
data.close()

with open("junk.txt", "r") as data:
    lines = data.readlines()
    for line in lines:
        print(line[0:-1])"""

#infile = open("mean_temperatures.txt", "r  ")

"""mean_temps = []
for line in infile:
    data = line.split()
    mean_temp = float(data[3])
    mean_temps.append(mean_temp)
print(max(mean_temps))
infile.close()


def process_data_line(line):
    pieces = line.split(",")
    date = pieces[1]
    month = int(date[4:6])
    day = int(date[6:8])
    sunshine = float(pieces[3])
    print(month, day, sunshine)

with open("christchurch_sunshine.csv", encoding="utf-8") as file:
    line = file.readline()
    while line and line.strip():
        process_data_line(line)
        line = file.readline()
    file.readline()
    file.readline()
    for line in file:
        if not line.strip():
            break
        fields = line.strip().split(",")
        date = fields[0]
        print(int(date[0:4]), int(date[6:8]), float(fields[3]))"""

#Example 1: Write all strings on one line.

"""lines = ["First line", "Second line", "Third line"]
with open("without_newlines.txt", "w", encoding="utf-8") as outfile:
    file.writelines(lines)"""

"""with open("sunshine_output.csv", "w", encodings="utf-8") as output:
    output.write("month, day, sunshine_hours\n")
    for line in lines[first_row:]:
        if line.strip() == "":
            break
        fields = line.strip().split(",")
        date = fields[1]
        month = int(date[4:6])
        day = int(date[6:8])
        sunshine = float(fields[3])
        output.write(f"{month}, {day}, {sunshine:.3f}\n")"""

"""names = ["Ane", "Ben", "Chen"]
for name in names:
    print(f"Hi {name}!")"""

"""with open("demo_file.txt", "w", encoding="utf-8") as infile:
    for line in infile:
        print(line.strip())"""


"""with open("demo_file.txt", "w", encodings="utf-8") as output:
    lines = file.readlines()
    for line in lines[:5]:
        print(line.strip())

fairy_count = 0

for line in lines:
    if "fairy" in line.lower():
        fairy_count += 1

summary = f"Number of lines containing 'fairy': {fairy_count}"
"""
"""group_a = ["Ane", "Ben"]
group_b = ["Ben", "Chen"]

print(set(group_a).intersection(set(group_b)))  # Output: {'Ben'}"""

import math
print(math.pi)
print(math.sqrt(23.456))

