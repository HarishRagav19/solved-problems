'''l = [400, 100, 500, 200, 300]
s = set(l)
if len(s)==1:
    print("equal")
else:
    n = len(l)
    smallest = l[0]
    second_smallest = l[0]

    if l[0] < l[1]:
        smallest, second_smallest = l[0], l[1]
    else:
        smallest, second_smallest = l[1], l[0]

    for i in range(2, n):
        if l[i] < smallest:
            second_smallest = smallest
            smallest = l[i]
        elif l[i] < second_smallest and l[i] != smallest:
            second_smallest = l[i]
    print(smallest, second_smallest)'''

l = [45,20,60,20]
s = set(l)
if len(s)==1:
    print("equal")
else:
    b = list(dict.fromkeys(l))
    b.sort()
    print(b)
    print(b[0],b[1])
#solved