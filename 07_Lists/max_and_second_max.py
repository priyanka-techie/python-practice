lst=list(map(int,input("Enter numbers:").split()))
max1=max2=-1
for num in lst:
  if num>max1:
    max2=max1
    max1=num
  elif num > max2 and num !=max1:
    max2=num
print("Max:",max1)
print("Second Max:",max2)