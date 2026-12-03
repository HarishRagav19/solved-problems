n = 219517
s = str(n)
result = []

for i in range(len(s)):
    digit = int(s[i])
    if digit==0 or digit==1:
        result.append(digit)
    for j in range(2, int(digit**0.5) + 1):
        if digit % j == 0:
            result.append(digit)
            break

if not result:
    print("-1")
else:
    print(sum(result))
