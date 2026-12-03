l = [0, 1]
n = 4
for i in range(2, n+1):
    a = 1*l[i-1] + 2*l[i-2] + 3
    l.append(a)
print(l)

print(l[n-1])