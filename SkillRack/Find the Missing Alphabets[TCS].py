s1 = "SkillRack"
s = list(s1.lower())

l = []
for i in range(ord('a'), ord('z')+1):
  l.append(chr(i))
print(l)
print(s)
r = ""
for i in l:
    if i not in s:
        r+=i
if r!='':
    print(r)
else:
    print("0")

#Solved on 16 August 2025