'''s = "leetcode"
l = list(s)
a = []
b = []
for i in range(len(s)):
    if s[i] in 'AEIOUaeiou':
        a.append(i)
        b.append(s[i])
b.reverse()

for i in range(len(b)):
    l[a[i]]= b[i]

s = ''.join(l)
print(s)'''  #Solved at July 14 2025 with 11 ms

s = "leetcode"
l = list(s)
a = 0
b = len(l) - 1

while a < b:
    if l[a] in 'AEIOUaeiou' and l[b] in 'AEIOUaeiou':
        l[a], l[b] = l[b], l[a]
        a += 1
        b -= 1
    else:
        if l[a] not in 'AEIOUaeiou':
            a += 1
        if l[b] not in 'AEIOUaeiou':
            b -= 1

print("".join(l))

#works perfectly by using two pointer concept with a runtime of only 4 ms
