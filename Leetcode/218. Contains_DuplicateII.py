# Not solved
a = [1,2,3,1,2,3]
b = []
k = 2
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] == a[j]:
            if i not in b:
                b.append(i)
            if j not in b:
                b.append(j)
print(b)

for i in range(len(b)-1):
    r = abs(b[i]-b[i+1])


if r<=k:
    print(True)
else:
    print(False)

#Not solved
