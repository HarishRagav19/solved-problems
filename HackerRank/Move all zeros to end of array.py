# Test Cases:
#       Test Case 1: Array Having zeros
#       Test Case 2: Array with no zeros
#       Test Case 3: Arrays with only zero

l = [3,5,0,0,4]
c = 0
for i in range(len(l)):
    if l[i]!=0:
        l[i],l[c]=l[c],l[i]
        c+=1
print(l)

'''#Two pointer concept
arr = [3, 5, 0, 0, 4]
n = len(arr)
pos = 0  # position to place the next non-zero

# Shift non-zero elements forward
for i in range(n):
    if arr[i] != 0:
        arr[pos] = arr[i]
        pos += 1

# Fill remaining with zeroes
while pos < n:
    arr[pos] = 0
    pos += 1

print(arr)'''


#solved on July 14 2025