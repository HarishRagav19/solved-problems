'''s = "everest"
l = []
for i in range(len(s)-1):
    a = s[i:i + 3]
    if a == a[::-1]:
        l.append(a)
print(l)
print(len(l))'''


s = "abccbaab"
count = 0
n = len(s)

for i in range(n):
    for j in range(i + 1, n):
        sub = s[i:j+1]
        if sub == sub[::-1]:
            count += 1

print(count)

#solved on July 13 2025