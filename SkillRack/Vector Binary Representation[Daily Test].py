n = 17
binary_list = []
for i in range(1,n+1):
    binary_list.append(bin(i)[2:])

max_length = len(binary_list[-1]) # I guess surely the last value would be the max
'''max_length = 0
for i in binary_list:
    temp = len(i)
    max_length = max(max_length, temp)'''

'''l = []
for i in range(max_length):
    temp2 = ""
    for b in binary_list:
        if i < len(b):   # only take if that row exists
            temp2 += b[i]
    l.append(temp2)
print(l)''' # Time limit is exceeding but working

l = []
for i in range(max_length):
    temp2 = []
    for j in binary_list:
        if i < len(j):
            temp2.append(j[i])
    l.append(''.join(temp2))

for i in range(max_length):
    print(l[i][::-1])

# Solved

