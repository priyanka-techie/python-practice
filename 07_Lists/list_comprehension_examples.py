lst=list(map(int,input("Enter numbers:").split()))
squares=[x*x for x in lst]
even_numbers =[x for x in lst if x%2==0]
print("Squares:",squares)
print("Even numbers:",even_numbers)