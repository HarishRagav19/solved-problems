switches = [['0','1111110'], ['1','0110000'], ['2', '1101101'], ['3', '1111001'], ['4','0110011']
    ,['5','1011011'],['6','1011111'],['7','1110000'],['8','1111111'],['9','1111011']]

n = 618235
l = []
for i in str(n):
    for j in range(len(switches)):
        if i in switches[j][0]:
            l.append(switches[j][1])
print(l)
s = "".join(l)
print(s)
r = 0
for i in range(len(s)):
    temp = int(s[len(s)-1-i])*2**i
    r+=temp
print(r)

