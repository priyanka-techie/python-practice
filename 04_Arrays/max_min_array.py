arr=[2,4,6,8,10,1]
maximum=arr[0]
minimum=arr[0]

for num in arr:
  if num > maximum:
    maximum=num
  if num < minimum:
    minimum = num
print("Max" ,maximum)
print("Min",minimum)
