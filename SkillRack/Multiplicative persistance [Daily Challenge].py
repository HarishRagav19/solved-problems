n = 49
l = []
count = 0
while n>=10:
    r = 1
    while n>0:
        r*=n%10
        n//=10
    n = r
    l.append(n)
    count+=1
print(l)
print(len(l))
print(count)