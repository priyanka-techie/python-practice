try:
  a=int(input("Enter numerator:"))
  b=int(input("Enter denominator:"))
  print(a/b)
except ZeroDivisionError:
  print("Error: Division by zero is not allowed.")
except ValueError:
  print("Error: Only numbers are allowed")
        