n=int(input("Enter number of terms"))
a,b=0,1
if n<=0:
  print("Enter the positive number")
elif n==1:
    print(a)
else:
   print(a)
   print(b)
   for i in range(3,n+1):
      c=a+b
      print(c)
      a,b=b,c
  