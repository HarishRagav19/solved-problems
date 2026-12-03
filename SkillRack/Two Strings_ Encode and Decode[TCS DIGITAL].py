#a = 'Hello, Sir'
#b = 'sjji yt yfqp'

#a = 'Good Morning'
#b = 'Fuuqj, Gfsfsf fsi Lwfujx'

#a = 'abc#123@xyz'
#b = 'Notebook Pen Pencil'

'''a = 'BK'
b = '*_#'
encode = ""
decode = ""


for idx in a:
    if idx.isdigit() or idx in '~`@!$#%^&*()':
        print(-1)
        exit()
else:
    for i in a.strip():
        if i==',' or i==' ' or i=='.':
            encode+=i
        else:
            encode+= chr(ord(i)+5)


for idx in b:
    if idx.isdigit() or idx in '~`@!$#%^&*()':
        print(-1)
        break
else:
    for i in b.strip():
        if i==',' or i==' ' or i=='.':
            decode+=i
        else:
            decode+= chr(ord(i)-5)


print(encode)
print(decode)'''

#a = 'BK'
#b = '*_#'

a = 'Hello, Sir'
b = 'sjji yt yfqp'
encode = ""
decode = ""
flag = []


for idx in a:
    if idx.isdigit() or idx in '~`@!$#%^&*()':
        flag.append(1)
flag.append(0)
for idx in b:
    if idx.isdigit() or idx in '~`@!$#%^&*()':
        flag.append(1)
flag.append(0)
print(flag)
if flag[0]==1 or flag[1]==1:
    print(-1)
    exit()
else:
    for i in a.strip():
        if i==',' or i==' ' or i=='.':
            encode+=i
        else:
            encode+= chr(ord(i)+5)

    for i in b.strip():
        if i==',' or i==' ' or i=='.':
            decode+=i
        else:
            decode+= chr(ord(i)-5)


print(encode)
print(decode)