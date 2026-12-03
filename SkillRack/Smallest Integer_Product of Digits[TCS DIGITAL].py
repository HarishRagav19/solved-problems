'''n = 91
l = [i for i in range(1,10)]
s = str(n)
if len(s)<3:
    two_digit = ""
    for i in range(len(l)):
        for j in range(len(l)):
            if l[i]*l[j]==n:
                if str(l[i]) and str(l[j]) in two_digit:
                    break
                else:
                    two_digit+=str(l[i])+str(l[j])
    print(int(two_digit))
else:
    three_digit = ""
    for i in range(len(l)):
        for j in range(len(l)):
            for k in range(len(l)):
                if l[i]*l[j]*l[k]==n:
                    if str(l[i]) and str(l[j]) and str(l[k]) in three_digit:
                        break
                    else:
                        three_digit+=str(l[i])+str(l[j])+str(l[k])
    print(int(three_digit))'''

'''n = 10
l = [i for i in range(1,10)]
s = str(n)
if len(s)<3:
    two_digit = ""
    for i in range(len(l)):
        for j in range(len(l)):
            if l[i]*l[j]==n:
                if str(l[i]) and str(l[j]) in two_digit:
                    break
                else:
                    two_digit+=str(l[i])+str(l[j])
    if not two_digit:
        print("-1")
    else:
        print(int(two_digit))
else:
    three_digit = ""
    for i in range(len(l)):
        for j in range(len(l)):
            for k in range(len(l)):
                if l[i]*l[j]*l[k]==n:
                    if str(l[i]) and str(l[j]) and str(l[k]) in three_digit:
                        break
                    else:
                        three_digit+=str(l[i])+str(l[j])+str(l[k])
    print(int(three_digit))'''

n = 85
digits = [i for i in range(2, 10)]
factors = []

temp = n
for d in range(9, 1, -1):
    while temp % d == 0:
        factors.append(d)
        temp //= d

if temp != 1:
    print(-1)
else:
    factors.sort()
    result = int(''.join(map(str, factors)))
    print(result)

# could not be solved one test case is always failed