try:
  num=int(input("Enter a number:"))
  print("you entered:",num)
except ValueError:
  print("Error: Please enter a valid number!")