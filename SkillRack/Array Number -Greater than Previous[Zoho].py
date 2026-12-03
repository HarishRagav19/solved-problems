l = [1,2,5,7,19,20,12,11,9,15,45,45]
r = [l[0]]
for i in range(len(l)-1):
    if l[i]>r[-1]:
        r.append(l[i])
print(r)

# Solved on 13 August 2025
# One condition was wrong so seeked help from copilot