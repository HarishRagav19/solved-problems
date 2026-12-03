a = "abcd"
b = "abcde"

'''diff = len(a)-len(b)
print(b[diff:])''' # works only sometimes

res = 0
for c in a:
        res ^= ord(c)
for c in b:
        res ^= ord(c)
print(chr(res))

#Solved on July 12 2025


