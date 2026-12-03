'''n = 5
l = [10,24,61,78,90]
k = 2
l1 = l[2:]
r = []
r1 = []
for i in l1:
    a = i%l[0]
    b = i+a
    r.append(b)
for j in r:
    x = j%l[1]
    y = j+x
    r1.append(y)
print(l1)
print(r)

final = l[:2]+r1
print(*final)''' # My code Works when k=2 only





n = 2
l = [10, 24, 61, 78, 90]
k = 3

l1 = l[k:]
r = []

for val in l1:
    temp = val
    for i in range(k):
        temp += temp % l[i]
    r.append(temp)

final = l[:k] + r

print(l1)
print(r)
print(*final)   # Modified Answer using copilot passed all test cases

#Solved on 12 August 2025
