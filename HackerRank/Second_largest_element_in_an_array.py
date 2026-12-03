# Test cases:
#    Test case 1: Array with No Duplicates
#    Test case 2: Array with Duplicates
#    Test case 3: Array with only same elements

'''l = [10, 10, 10]
d = list(dict.fromkeys(l))
d.sort()
if len(d)!=1:
    print(d[-2])
else:
    print(-1)'''    # my solution

l = [12,35,1,10,34,1]
g = -1
sg = -1
for i in range(len(l)):
    if l[i]>g:
        sg=g
        g = l[i]

    elif l[i]<g and l[i]>sg:
        sg=l[i]
print(sg)

#solved on 14th July
