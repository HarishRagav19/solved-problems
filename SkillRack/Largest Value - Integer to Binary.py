n = 392
s = str(n)
l = []
for i in s:
    a = bin(int(i))[2:]
    b = s.replace(i,a)
    l.append(int(b))
print(l)
print(max(l))

'''n = 121
s = str(n)
l = []
for i in range(len(s)):
    digit = s[i]
    binary = bin(int(digit))[2:]
    new_str = s[:i] + binary + s[i+1:]
    l.append(int(new_str))
print(l)
print(max(l))'''


#solved on 17 August 2025
#No AI Tools Hurray!!!!!