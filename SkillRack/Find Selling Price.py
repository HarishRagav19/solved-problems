'''s = "2r3a40c30k"
l = []
r = []
for i in range(len(s)-1):
    if s[i].isdigit() and s[i+1].isdigit():
        a = s[i]+s[i+1]
        l.append(int(a))
    elif s[i].isdigit() and s[i+1].isalpha():
        b = s[i]
        l.append(int(b))
print(l)''' # My code: Doesn't fit to all the cases

s = "hi55hg99"
l = []
r = []
i = 0
while i < len(s)-1:
    if s[i].isdigit() and s[i+1].isdigit():
        a = s[i] + s[i+1]
        l.append(int(a))
        i += 2
    elif s[i].isdigit() and s[i+1].isalpha():
        l.append(int(s[i]))
        i += 1
    else:
        i += 1
if s[-1].isdigit() and s[-2].isalpha():
    l.append(int(s[-1]))
print(l)
print(sum(l))

'''s = "hi55ui5"
l = []
i = 0

while i < len(s):
    if i + 1 < len(s) and s[i].isdigit() and s[i+1].isdigit():
        l.append(int(s[i] + s[i+1]))
        i += 2
    elif i + 1 < len(s) and s[i].isdigit() and s[i+1].isalpha():
        l.append(int(s[i]))
        i += 1
    elif s[i].isdigit():
        l.append(int(s[i]))
        i += 1
    else:
        i += 1

print(l)
print(sum(l))''' # Fully working code









