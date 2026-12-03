n = 99937768
alpha= []
for i in range(ord('a'),ord('z')):
    alpha.append(chr(i))
print(alpha)

s = str(n)
result=[]
for i in s:
    result.append(alpha[int(i)])
print("".join(result))