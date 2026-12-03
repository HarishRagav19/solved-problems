'''n = 3
l = [[10,300],[20,550],[15,460]]
mini = []
for i in range(len(l)):
    a = l[i][1]/l[i][0]
    mini.append(float(format(a,".2f")))
print(mini.index(max(mini))+1)'''

n = int(input())
l = []
for i in range(n):
    get = input().strip().split()
    l.append(get)
print(l)
mini = []
for i in range(len(l)):
    a = int(l[i][1])/int(l[i][0])
    mini.append(float(format(a,".2f")))
print(mini.index(max(mini))+1)

#