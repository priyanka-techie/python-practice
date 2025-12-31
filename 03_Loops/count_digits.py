num=int(input("Enter the number"))
count=0
while num>0:
  count +=1
  num//=10
print("Number of digits:", count)