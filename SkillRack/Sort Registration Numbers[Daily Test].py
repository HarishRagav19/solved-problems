l = [
    "20EC001",
    "20EC002",
    "19EC003",
    "19IT001",
    "19IT002",
    "19IT003",
    "20CS001",
    "20CS002",
    "20IT001",
    "20IT002",
    "21CS001",
    "21CS003",
    "21CS004",
    "21CS005",
    "21CS002",
    "19EC004",
    "19EC005",
    "19EC006"
]

'''yy = []
dd = []
nnn = []

temp1 = l[0][0:2]
temp2 = l[0][2:4]
temp3 = l[0][4:]
print(temp1)
print(temp2)
print(temp3)'''

'''for i in range(len(l)):
    yy.append(l[i][0:2])
    dd.append(l[i][2:4])
    nnn.append(l[i][4:len(l)])

yy.sort(reverse=True)
dd.sort()
print(yy)
print(dd)
print(nnn)'''

'''sorted_l = sorted(l, key=lambda x: (-int(x[0:2]), x[2:4], int(x[4:])))

# Print result
for reg in sorted_l:
    print(reg)'''

key_list = []
for item in l:
    year = int(item[0:2])
    dept = item[2:4]
    roll = int(item[4:])
    key_list.append([ -year, dept, roll, item ])


key_list.sort()
sorted_l = []
for entry in key_list:
    sorted_l.append(entry[3])


for reg in sorted_l:
    print(reg)

#solved