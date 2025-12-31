lst=list(map(int,input("Enter numbers:").split()))
k=int(input("Enter rotation value"))
n=len(lst)
k=k%n
print("Left rotation:",lst[k:]+lst[:k])
print("Right rotation:",lst[-k:] + lst[:-k])