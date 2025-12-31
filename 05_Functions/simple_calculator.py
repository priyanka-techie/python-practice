def add(a,b):
  return a+b
def sub(a,b):
  return a-b
def mul(a,b):
  return a*b
def div(a,b):
    if b==0:
      return "Cannot divide by zero"
    return a/b
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
print("\n 1.Addition\n 2.Subtraction\n 3.Multiply\n 4.Division") 
choice =input("Choose option:")
if choice=="1":
  print(add(num1,num2))
elif choice=="2":
  print(sub(num1,num2))
elif choice=="3":
  print(mul(num1,num2))
elif choice=="4":
  print(div(num1,num2))
else:
  print("Invalid choice")

