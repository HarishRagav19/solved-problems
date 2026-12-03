''''n = 3
l = ['468', '120', '9*5']
out = 1573

temp_sum =[]
missing_value = ''   #anthe missing number 9*5   #985
for i in l:
    if i.isdigit():
        temp_sum.append(i)

for i in l:
    if i not in temp_sum:
        missing_value = i

current_sum = 0 # anthe missing number thavire irruke meethi number ode sum
result = []
for i in temp_sum:
    current_sum += int(i)
    result.append(int(i))

needed_value = out - current_sum
result.append(needed_value)
print(needed_value)
print(result)'''

n = 4
l = ['15', '*8652', '987','52364']
out = 152018


temp_sum =[]
missing_value = '' #anthe missing number 9*5   #985
missing_value_index = 0
for i in l:
    if i.isdigit():
        temp_sum.append(i)

for i in l:
    if i not in temp_sum:
        missing_value = i
        missing_value_index = l.index(missing_value)

current_sum = 0 # anthe missing number thavire irruke meethi number ode sum
result = []
for i in temp_sum:
    current_sum += int(i)
    result.append(int(i))

needed_value = out - current_sum
result.insert(missing_value_index, needed_value)
print(needed_value)
print(result)



