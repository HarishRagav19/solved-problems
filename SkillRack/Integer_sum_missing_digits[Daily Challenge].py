n = 4
l = [4647, 67865, 150, 321879]

s = [str(i) for i in l]
digits = [str(i) for i in range(0,10)]
missing_numbers =[]

for i in s:
    r = ''
    for j in digits:
        if j not in i:
            r+=j
    missing_numbers.append(int(r[::-1]))

print(missing_numbers)
print(sum(missing_numbers))
