arr=[1,2,1,2,3,4,5,5,6]
for i in range(len(arr)):
    if arr[i] !=-1:
        value = arr[i]
        count = 0
        for j in range(len(arr)):
           if value==arr[j]:
             count+= 1
             arr[j] = -1
        print("Frequency of" , value,":", count)