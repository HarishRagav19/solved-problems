s = "ThisIsAnAutomationEra"
r = s.lower()
index = []
for i in range(len(s)):
    if s[i].isupper():
        index.append(i)
index.pop(0)
print(index)
print(r)


for i,j in enumerate(index):
    r= r[:j+i]+' '+r[j+i:]
print(r)

#solved on 16 August 2025