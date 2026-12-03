s = "Aabac#1123"
l = list(s)
result = []

for i in range(len(s)):
    result.append([l[i],l.count(l[i])])

final = []
for i in range(len(result)):
    if result[i][1]==1:
        final.append(l[i])
print(final)
print(len(final))