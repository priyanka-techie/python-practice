arr=[1,2,2,3,4,3,5,4]
unique=[]
for num in arr:
  if num not in unique:
    unique.append(num)
print("After removing duplicates:", unique)