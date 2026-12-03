a = 5
b = 10
index_representation = [4,6,2,1,3,5]
values = []

for i in range(a,b+1):
    values.append(i)
print(values)

result = []
for i in index_representation:
    result.append(values[i-1])
print(result)