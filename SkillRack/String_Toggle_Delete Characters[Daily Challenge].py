s = "a1bcD2e3"
b = "01101001"
result = []
for i in range(len(s)):
    if b[i] == '1':
        if s[i].isdigit():
            continue
        else:
            result.append(s[i].swapcase())
    else:
        result.append(s[i])

print("".join(result))
