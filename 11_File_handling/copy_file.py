src=input("Enter source file:")
dest=input("Enter destination file:")
try:
  with open(src,"r") as f1:
    data=f1.read()
  with open(dest,"w")as f2:
    f2.write(data)
  print("File copied successfully!")
except FileNotFoundError:
  print("Source file does not exist!")