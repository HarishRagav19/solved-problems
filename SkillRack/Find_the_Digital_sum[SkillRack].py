get = 9879871
l = []
for i in str(get):
    l.append(int(i))
s = sum(l)

while len(str(s))>=2:
    temp = 0
    for i in str(s):
        temp+=int(i)
    s = temp

print(s)
# solved on July 13 2025

'''Question:
Print the sum of digits until you get a single digit number
n= 45102
i=0: 4+5+1+0+2->12 continue
i=1: 1+2->3 stop
'''
