# Python writing file (.txt, .json, .csv)

# 1. txt file writing
employees = ["Nita", "Levin", "Vanntham"]
text_data = "I love Nita!"

# file_path = "output.txt"
file_path = "C:/Users/DELL/Desktop/output.txt" # to generate the file within the same folder

# with open(file=file_path, mode="w") as file: "w = Write file"
# # with open(file_path, "w") as file: "a = Append"
# with open(file=file_path, mode="x") as file: "x = create"
try:
    with open(file_path, "a") as file: # w = write a file
       for employee in employees:
           file.write(employee + "\n")
       print(f"txt file '{file_path}' was created")
except FileExistsError:
    print("That file already exist!")

# 2. json file writing
import json
employee = {
    "name": "Nita",
    "age": 17,
    "job": "Accounting"
}

file_path = "C:/Users/DELL/Desktop/output.json"

try:
    with open(file_path, "w") as file:
        json.dump(employee, file, indent=4) # indent = add key value and number of key value is space
        print(f"json file '{file_path}' was created")
except FileExistsError:
    print("That file already exists!")

# 3. csv file writing
import json
import csv
employees = [["name", "age", "job"],
            ["Levin", 18, "Web Developer"],
            ["Nita", 17, "Cyber Security"],
            ["Vanntham", 19, "Software Developer"]]

file_path = "C:/Users/DELL/Desktop/output.csv"

try:
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print("That file already exists!")

