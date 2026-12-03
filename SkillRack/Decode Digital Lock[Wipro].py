n = 1634
a = 0
b = 0
calculated_value = 0
s = str(n)
length = len(s)
for i in s:
    a = int(i)**length
    calculated_value +=a

if n==calculated_value:
    for i in range(length):
        if int(s[i])%2==0:
            b += int(s[i])
else:
    for i in range(length):
        if int(s[i])%2!=0:
            b += int(s[i])
print(b)


