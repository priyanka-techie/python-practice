lst=list(map(int,input("Enter numbers:").split()))
freq={}
for num in lst:
  freq[num]=freq.get(num,0)+1
  print(freq)