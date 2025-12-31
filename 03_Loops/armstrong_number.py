n=int(input("Enter the number"))
sum=0
temp=n
while temp>0:
      digit =temp % 10
      sum+=digit**3 #Check whether a number is an armstrong number(3-digit)
      temp //=10
if sum==n:
   print("Armstrong Number")
else:
   print("Not an armstrong number")
