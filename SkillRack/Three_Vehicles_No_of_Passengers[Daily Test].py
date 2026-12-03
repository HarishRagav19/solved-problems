l = [15,10,12]
result = [*l]
a = l[0]+l[1]
b = l[0]+l[2]
c = l[1]+l[2]
d = l[0]+l[1]+l[2]
result.extend([a, b, c, d])
result.sort()
print(*result)


'''l = [15, 10, 12]
result = [*l]
for i in range(len(l)):
    for j in range(i + 1, len(l)):
        result.append(l[i] + l[j])
result.append(sum(l))
result.sort()
print(*result)'''

#Solved on 15 August 2025