s = "195"
l = []

for i in range(len(s)):
    for j in range(len(s)):
        for k in range(len(s)):
            if i != j and j != k and i != k:
                l.append(int(s[i] + s[j] + s[k]))
l.sort()
print(l)
