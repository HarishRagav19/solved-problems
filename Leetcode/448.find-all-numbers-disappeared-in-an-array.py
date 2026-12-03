'''l = [1,1]
max_value = len(l)+1
l2 = list(range(1,max_value))
print(l2)
missing= []
for i in l2:
    if i not in l:
        missing.append(i)
print(missing)''' # Time limit exceeding for bigger arrays

'''l = [1,2]
s = set(l)
result = []
for i in range(1, len(l)+1):
    if i not in s:
        result.append(i)
print(result)''' #removes duplicates

# solved on July 16 2025

'''def missing(n):
    s = set(l)
    return [i for i in range(1, len(l) + 1) if i not in s]
l = [4,3,2,7,8,2,3,1]
print(missing(l))''' # Leetcode solution






