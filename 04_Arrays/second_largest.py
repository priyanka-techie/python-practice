arr=[10,5,20,8]
largest=arr[0]
second =-1
for num in arr:
  if num > largest:
    second = largest
    largest = num
  elif num > second and num !=largest:
    second = num
print("Second largest:" , second)