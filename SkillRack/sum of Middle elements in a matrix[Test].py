# Leave all the edges and calculate only the middle numbers

n = 4  #matrix size
matrix = [[2,3,4,5],[1,5,3,2],[3,3,9,8],[9,7,6,5]]
'''for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)'''

total = 0
for i in range(n):
    for j in range(n):
        if i!=0 and i!=n-1 and j!=0 and j!=n-1:
            total += matrix[i][j]

print(total)