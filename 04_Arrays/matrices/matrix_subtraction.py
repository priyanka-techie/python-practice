A=[[5,7], [8,9]]
B=[[1,6],[7,8]]
result=[[0,0],[0,0]]
for i in range(len(A)):
  for j in range(len(A[0])):
    result[i][j]= A[i][j] - B[i][j]
print("Subtraction:" ,result)
