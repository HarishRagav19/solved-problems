'''l = [[3,4],[4,3]]
diagonal_length = []

for i in l:
    temp = 0
    for j in i:
        temp+= j*j
    diagonal_length.append((temp)**0.5)

max_diagonal_length = max(diagonal_length)
max_diagonal_length_index = diagonal_length.index(max_diagonal_length)

rect = 1
for i in l[max_diagonal_length_index]:
    rect *=i
print(rect)'''

l = [[9,3],[8,6]]
diagonal_length = []

for i in l:
    temp = 0
    for j in i:
        temp+= j*j
    diagonal_length.append((temp)**0.5)

max_diagonal_length = max(diagonal_length)
max_diagonal_length_index = []
for i in range(len(diagonal_length)):
    if diagonal_length[i] == max_diagonal_length:
        max_diagonal_length_index.append(i)

rect = []
for i in max_diagonal_length_index:
    rect.append(l[i])

result = []
for k in rect:
    temp = 0
    for j in range(len(k)):
        temp = k[0]*k[1]
    result.append(temp)
print(max(result))






