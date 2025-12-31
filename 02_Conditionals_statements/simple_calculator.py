num1=float(input("Enter the first number"))
num2=float(input("Enter the second number"))
print("Choose an operation: Addition(+)\n Subtraction(-)\n Multiplication(*)\n Division(/)\n")
op=input("Enter operator:")
if op=="+":
  print("Result:",num1+num2)
elif op=="-":
  print("Result:",num1-num2)
elif op=="*":
  print("Result:",num1*num2)
elif op=="/":
    if num2==0:
       print("Cannot divide by zero")
    else:
       print("Result:",num1/num2)
else:
   print("Invalid operator")