A=[[1,2,3], [4,5,6]]
rows=len(A)
cols=len(A[0])
transpose = [[0]*rows for _ in range(cols)]
for i in range(rows):
    for j in range(cols):
        transpose[j][i] = A[i][j]
print("Transpose:" ,transpose)
