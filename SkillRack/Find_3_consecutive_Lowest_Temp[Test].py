l = [12,17,21,4,6,9,17,30]
a = []
i = 0
j = 1
k = 2
while k<len(l):
    avg = (l[i] + l[j] + l[k])/3
    a.append(avg)
    i+=1
    j+=1
    k+=1
print(a)
print(format(min(a),".2f"))


'''l = [12, 17, 21, 4, 6, 9, 17, 30]
a = []

for i in range(len(l) - 2):
    avg = (l[i] + l[i + 1] + l[i + 2]) / 3
    a.append(avg)

print(a)
print(min(a))'''
