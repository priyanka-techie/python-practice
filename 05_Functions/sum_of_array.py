def array_sum(arr):
  total = 0
  for num in arr:
    total+=num
  return total
arr=[10,20,30,40]
print("Sum", array_sum(arr))