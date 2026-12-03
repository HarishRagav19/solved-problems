s = "001001101100"
n = 4
l = []
i = 0
for i in range(len(s)-n):
    l.append(s[i:i+n])

for i in range(len(l)):
    l[i] = int(l[i], 2)

print(l)
print(max(l))