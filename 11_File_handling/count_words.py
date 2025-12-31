with open("sample.txt","r") as f:
  content=f.read().split()
  print("Total words:",len(content))