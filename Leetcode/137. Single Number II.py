n = [0,1,0,1,0,1,99]

#Removing the duplicates
l = list(dict.fromkeys(n))
print("Duplicated removed from the input->",l)

#Counts taken
count = []
for i in range(len(l)):
    count.append(n.count(l[i]))
print("The counts are->",count)

#taking the number from count which as the value 1
index = count.index(1)
print(index)

#final
final = l[index]
print("The final answer->",final) # Solved on Dec 7 2026 but 3027 ms
#-----------------------------------------------------------------------------
