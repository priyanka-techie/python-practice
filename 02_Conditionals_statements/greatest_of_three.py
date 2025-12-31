x=int(input("Enter the first number"))
y=int(input("Enter the second number"))
z=int(input("Enter the third number"))
if x>y and x>z:
  print(x,"is the largest")
elif y>z and y>x:
     print(y,"is the largest")
else:
    print(z,"is the largest")
