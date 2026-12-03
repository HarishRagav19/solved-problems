# n = 6
# og_l = [10, 9, 15, 12, 14, 5]

n = 4
og_l = [174, 27, 120, 79]

og_bin = [bin(i)[2:] for i in og_l]
print(og_bin)

lsb = []
for i in og_bin:
    temp = ''
    for j in i:
        temp = i[-1]
    lsb.append(temp)
print(lsb)

poped = []
for i in og_bin:
    temp = ''
    for j in i:
        temp = i[:-1]
    poped.append(temp)
print(poped)

temp = poped[0]
temp2 = lsb[-1]
first_bit = temp2+temp

modified_bit = []
modified_bit.append(first_bit)

lsb.pop(-1)
poped.pop(0)

print(lsb)
print(poped)

for i in range(len(lsb)):
    f = lsb[i] + poped[i]
    modified_bit.append(f)
print(modified_bit)

final = []
for i in modified_bit:
    final.append(int(i,2))
print(final)