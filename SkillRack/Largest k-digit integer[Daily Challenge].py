n = 21541094
s = str(n)
k = 4
result = []

for i in range(len(s)):
    temp = s[i:i+k]
    result.append(int(temp))
print(max(result))

'''n = 21541094
k = 4
result = []

length = 0
temp = n
while temp > 0:
    temp //= 10
    length += 1

for i in range(length - k + 1):
    # Shift to get the k digits starting from position i
    divisor = 10 ** (length - k - i)
    k_digit_num = (n // divisor) % (10 ** k)
    result.append(k_digit_num)

print(max(result))'''