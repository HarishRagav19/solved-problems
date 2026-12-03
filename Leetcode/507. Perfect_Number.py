'''a = 28
b = []
for i in range(1,a):
    if a%i==0:
        b.append(i)
if sum(b)==a:
    print(True)
else:
    print(False)''' #time complexity is too much high

import math
a = 28
b = [1]

for i in range(2, int(math.sqrt(a)) + 1):
    if a % i == 0:
        b.append(i)
        if i != a // i:  # Avoid adding square roots twice
            b.append(a // i)

if sum(b) == a:
    print(True)
else:
    print(False)

#solved on July 12 2025
