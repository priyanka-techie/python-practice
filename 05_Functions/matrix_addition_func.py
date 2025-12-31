def matrix_add(A,B):
  result=[[0 for _ in range(len(A[0]))] for _ in range(len(A))]
  for i in range(len(A)):
    for j in range(len(A[0])):
      result[i][j] = A[i][j] +B[i][j]
  return result
A=[[1,2], [3,4]]
B=[[5,6], [7,8]]

print(matrix_add(A,B))