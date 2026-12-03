'''l = [96,93,96,93,91,93,91,93,91] #[92, 86, 95, 85, 85, 87, 82, 82, 82]   #
a = l[0]+l[3]+l[6]   #a = l[0:len(l):3]
b = l[1]+l[4]+l[7]
c = l[2]+l[5]+l[8]
result = []
result.append(round(a/3, 2))
result.append(round(b/3, 2))
result.append(round(c/3, 2))
maximum = max(result)

for i in range(len(result)):
    if result[i]==maximum:
        print(f"Candidate Number:{i+1}")'''

l = [96, 93, 96, 93, 91, 93, 91, 93, 91]
a = b = c = 0
result=[]
for i in range(0, len(l), 3):
    a += l[i]
    b += l[i+1]
    c += l[i+2]
result.append(round(a/3, 2))
result.append(round(b/3, 2))
result.append(round(c/3, 2))
maximum = max(result)

for i in range(len(result)):
    if result[i]==maximum:
        print(f"Candidate Number:{i+1}")
