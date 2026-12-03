# A number which is greater than all the other numbers to it's right is known as leader
l = [10,17,4,3,5,2]
r = []
for i in range(len(l)-1):
    if l[i]> max(l[i+1:]):
        r.append(l[i])
print(*r+[l[-1]])

# Solved on 13 August 2025
# No Copilot