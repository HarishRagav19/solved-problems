s = "                "

count = 1
if s == "":
    print(0)
else:
    for i in range(len(s)):
        if s[i]==" ":
            count+=1
    print(count)