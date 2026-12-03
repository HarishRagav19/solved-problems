get = "5-4=20"
l = []
operators = ['+','-','*','/','=']
for i in get:
    if i in operators:
        l.append(get.index(i))
a = int(get[:l[0]])
b = int(get[l[0]+1:l[1]])
c = int(get[l[1]+1:])

if a+b==c:
    print(operators[0])
elif a-b==c:
    print(operators[1])
elif a*b==c:
    print(operators[2])
else:
    print(operators[3])