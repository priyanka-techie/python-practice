class NegativeAgeError(Exception):
  pass
try:
  age=int(input("Enter age:"))
  if age <0:
    raise NegativeAgeError("Age cannot be negative!")
  print("Age is:",age)
except NegativeAgeError as e:
  print("custom Error:",e)