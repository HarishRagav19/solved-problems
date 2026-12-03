'''l = [10,20,30,20,30,10,30,20]
s = set(l)
r = []
for i in s:
    a = l.count(i)
    r.append((i,a))
print(r)
max_item = max(r, key=lambda x: x[1])
print(max_item[0])'''

#Solved on 11 July 2025

'''l = [10, 20, 30, 20, 30, 10, 30, 20]
freq = {}
for i in l:
    freq[i] = freq.get(i, 0) + 1
print(freq)
most_repeating = max(freq, key=freq.get)
print(most_repeating)'''

from collections import Counter
l = [10, 20, 30, 20, 30, 10, 30, 20]
freq = Counter(l)
print(freq)
most_repeating = max(freq, key=freq.get)
print(most_repeating)

