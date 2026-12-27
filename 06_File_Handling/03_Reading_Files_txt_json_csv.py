# Python reading file (.txt, .json, .csv)

# txt file reading
file_path = "C:/Users/DELL/Desktop/input.txt"

try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You don't have permission to read this file")

# Json file reading
import json

file_path = "C:/Users/DELL/Desktop/input.txt"

try:
    with open(file_path, "r") as file:
        content = json.load(file)
        print(content)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You have no permission to read that file")

# csv file reading

import csv

file_path = "C:/Users/DELL/Desktop/input.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file) # give a memory address
        for line in content:
            print(line[0]) # output =  name 
            print(line[1]) #           age
            print(line[3]) #           job
        print(content)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("You have no permission to read that file")

