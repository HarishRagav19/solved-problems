s = 'SouthIndia'
ascii_s = [ord(i) for i in s]
result = ''
for i in ascii_s:
    if i%2==0:
        result+='0'
    else:
        result+='1'
print(result)
print(int(result,2))