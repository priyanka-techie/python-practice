lst=list(map(int,input("Enter numbers:").split()))
n=max(lst)
expected_sum=n*(n+1)//2
actual_sum=sum(lst)
print("Missing number:",expected_sum - actual_sum)