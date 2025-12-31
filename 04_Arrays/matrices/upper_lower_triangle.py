P=[[3,2,1],
   [4,5,6],
   [9,8,7]]
print("Upper Triangle:")
for i in range(len(P)):
   for j in range(len(P)):
      if j>=i:
         print(P[i][j],end=" ")
      else:
         print("0",end=" ")
   print()
print("Lower Triangle:")
for i in range(len(P)):
   for j in range(len(P)):
      if j<=i:
         print(P[i][j],end=" ")
      else:
         print("0",end=" ")
   print()
   
   