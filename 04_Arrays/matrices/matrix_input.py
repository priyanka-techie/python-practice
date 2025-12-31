rows=int(input("Enter how many rows"))
cols=int(input("Enter how many columns"))
matrix=[]
for i in range(rows):
  row =[]
  for j in range(cols):
    value=int(input(f"Enter element [{i}][{j}]:"))
    row.append(value)
  matrix.append(row)
print("Matrix:", matrix)