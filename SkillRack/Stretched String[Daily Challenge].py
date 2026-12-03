'''s = "cake"
stretched = "cccaaakkkeee"

count = []
for i in s:
    if i in stretched:
        count.append([i, stretched.count(i)])

count_s = []
for i in s:
    count_s.append([i, s.count(i)])

if count[0][0] and count[1][0] == count_s[0][0] and count_s[1][0]:
    maxm = 0
    for i in range(len(count)):
        temp = count[i][1]//count_s[i][1]
        maxm = max(maxm,temp)

    result = ''
    for i in s:
        result += i * maxm


    if result == stretched:
        print(True)
    else:
        print(False)

else:
    maximum = 0
    for i in range(len(count)):
        temp  = count[i][1]
        maximum = max(maximum, temp)

    result = ''
    for i in s:
        result+= i*maximum

    if result == stretched:
        print(True)
    else:
        print(False)'''

s = "cake"
stretched = "cccaaakkkeee"

count = []
for i in s:
    if i in stretched:
        count.append([i, stretched.count(i)])

count_s = []
for i in s:
    count_s.append([i, s.count(i)])


print(count)
print(count_s)
# ✅ Dynamic check for all elements instead of first two only
if all(count[i][0] == count_s[i][0] for i in range(len(count))):
    maxm = 0
    for i in range(len(count)):
        temp = count[i][1] // count_s[i][1]
        maxm = max(maxm, temp)

    result = ''
    for i in s:
        result += i * maxm

    if result == stretched:
        print(True)
    else:
        print(False)

else:
    maximum = 0
    for i in range(len(count)):
        temp = count[i][1]
        maximum = max(maximum, temp)

    result = ''
    for i in s:
        result += i * maximum

    if result == stretched:
        print(True)
    else:
        print(False)

