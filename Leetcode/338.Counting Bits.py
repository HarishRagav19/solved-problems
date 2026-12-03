n = 5
l = []
count = []
for i in range(0,n+1):
    l.append(bin(i)[2:])

for i in l:
    count.append(i.count('1'))
print(count)
print(l)