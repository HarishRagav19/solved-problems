'''n = int(input())
a,b = map(str, input().split())
result = int(a,n)+int(b,n)
print(result)
print(type(result))'''

# Solved on 11 August 2025

# 1*3^i
n = 3
a = "11"
b = "201"
a1 = 0
b1 = 0

l = []

for i in range(len(a)):
    d = int(a[i])*n **(len(a)-1-i)
    a1 = a1 + d
l.append(a1)

for j in range(len(b)):
    e = int(b[j])*n **(len(b)-1-j)
    b1 = b1 + e
l.append(b1)

print(a1+b1)
print(sum(l))