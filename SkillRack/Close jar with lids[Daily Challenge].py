n = 4
l = [11,12,11,11]  #odd-> Jar   #even->lids

jar = []
lid = []

for i in l:
    if i%2==0:
        lid.append(i)
    else:
        jar.append(i)

count = 0
for i in jar:
    if i+1 in lid:
        lid.remove(i+1)
        count+=1
print(count)
# solved



