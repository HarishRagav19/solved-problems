#n = 5
#l = [12, 10, 8, 15, 22]

'''n = 4
l = [100, 64, 55, 72]

binary_rep = [[bin(i)[2:]] for i in l]
print(binary_rep)

index_count = []
for i in range(5):
    temp = binary_rep[i][0]
    temp2 = []
    for j in range(len(temp)):
        if temp[j] == '1':
            temp2.append(j)
    index_count.append(temp2)
print(index_count)

index_count = []
for i in range(n):
    temp = binary_rep[i][0]
    temp2 = []
    for j in range(len(temp)):
        if temp[j] == '1':
            temp2.append(j)
    index_count.append(temp2[-1]) #anthe last index of '1' ye matum append panren
print(index_count)


temp2 = binary_rep[0][0]
for j in range(0, len(temp2)):
    temp3 = 2 ** j
    for i in range(len(temp2)-1 , -1, -1):
        temp4 = int(temp2[i])
        temp5 = temp4 * temp3
    calculated_power.append(temp5)
print(calculated_power)

calculated_power = []
for i in binary_rep:
    binary_str = i[0]
    temp_list = []
    length = len(binary_str)

    for j in range(length):
        bit = int(binary_str[j])
        power = 2 ** (length - 1 - j)  # Position from right to left
        temp_list.append(bit * power)
    calculated_power.append(temp_list)
#print(calculated_power)

adding_value = []
for i in range(len(calculated_power)):
    t = calculated_power[i]
    tt = index_count[i]
    adding_value.append(t[tt])
print(adding_value)
print(sum(adding_value))'''


n = 4
l = [100, 64, 55, 72]

binary_rep = [[bin(i)[2:]] for i in l]
print(binary_rep)

index_count = []
for i in range(n):
    temp = binary_rep[i][0]
    temp2 = []
    for j in range(len(temp)):
        if temp[j] == '1':
            temp2.append(j)
    index_count.append(temp2[-1]) #anthe last index of '1' ye matum append panren
print(index_count)

calculated_power = []
for i in binary_rep:
    binary_str = i[0]
    temp_list = []
    length = len(binary_str)

    for j in range(length):
        bit = int(binary_str[j])
        power = 2 ** (length - 1 - j)  # Position from right to left
        temp_list.append(bit * power)
    calculated_power.append(temp_list)
#print(calculated_power)

adding_value = []
for i in range(len(calculated_power)):
    t = calculated_power[i]
    tt = index_count[i]
    adding_value.append(t[tt])
print(adding_value)
print(sum(adding_value))