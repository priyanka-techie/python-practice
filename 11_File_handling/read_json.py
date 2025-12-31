import os

path = r"C:\Users\HP\Desktop\Python_Practice\11_File_handling\data.json"

with open(path, "r") as f:
    data = f.read()

print(data)



