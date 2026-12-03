s = "GooD mORniNg12_3"
r = ""
for i in s:
    if i.isalpha():
        r+=i.swapcase()
    elif i.isdigit():
        r+=i
    else:
        r+=i
print(r)