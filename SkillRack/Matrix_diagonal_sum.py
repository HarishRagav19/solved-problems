# Calculate only the sum of diagonals in the matrix
# Don't Include the repeated values

n = int(input())
l = []
for i in range(n):
    get = list(map(int, input().split()))
    l.append(get)
s = 0
for i in range(n):
    s+=l[i][i]
    if i!=n-1-i:
        s+=l[i][n-1-i]
print(s)

#Solved on July 24 2025