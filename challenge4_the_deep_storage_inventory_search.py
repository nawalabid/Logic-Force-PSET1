def  inventory_search(matrix,k):
    n=len(matrix)
    low=matrix[0][0]
    high=matrix[n-1][n-1]

    while low<high:
        mid=(high+low)//2
        count = 0
        row=n-1
        col=0

        while row>=0 and col<n:
            if matrix[row][col]<=mid:
                count+=(row+1)
                col+=1
            else:
                row-=1
        if count<k:
            low=mid+1
        else:
            high=mid

    print("kth smallest value:", low)
    return low

matrix=[[1, 5, 9], [10, 11, 13], [12, 13, 15]]
r=len(matrix)
c=len(matrix[0])
print("Matrix:", matrix)
sorted_matrix = []
for i in range(r):
    for j in range(c):
        sorted_matrix.append(matrix[i][j])
        sorted_matrix.sort()
print("Sorted view list:", sorted_matrix)

inv_srch=inventory_search(matrix,k=8)
