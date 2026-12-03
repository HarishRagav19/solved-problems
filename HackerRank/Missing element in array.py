'''l = [8, 2, 4, 5, 3, 7, 1]
if len(l) == 1:
    print(l[0]+1)
else:
    le = len(l)+1
    l2 = list(range(1,le+1))
    print(l2)
    m = 0
    for i in l2:
        if i in l:
            continue
        else:
            m = i
    print(m)''' # fails more at single digit arrays

# using Arthmetic Progression
l = [2,3]
n = len(l)+1
actual_sum = sum(l)
real_sum = n*(n+1)//2
print(actual_sum, real_sum)
result = abs(actual_sum - real_sum)
print(result)

#solved on July 16 2025