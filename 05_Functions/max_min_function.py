def find_max_min(arr):
  maximum=arr[0]
  minimum=arr[0]
  for num in arr:
    if num>maximum:
      maximum=num
    if num<minimum:
      minimum=num
  return maximum,minimum
arr=[3,1,9,4]
max_val,min_val=find_max_min(arr)
print("Max:", max_val, "Min:", min_val)    
  