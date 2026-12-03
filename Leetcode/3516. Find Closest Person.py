x = 1
y = 5
z = 3

r1 = (z-x)
r2 = (z-y)


if r1<0:
    r1 = r1*-1
if r2<0:
    r2 = r2*-1


if r1<r2:
    print(1)
if r2<r1:
    print(2)
if r1==r2:
    print(0)
