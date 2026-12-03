# Choose 4 elements from the list such that it satisfies the constraint A*B=C*D

#Solution I chose:
    # Moving 2-pointer concepts
        # One Pointer is moving from start to end with all combinations [A*B]
        # Another Pointer is moving from last to first with all combinations [C*D]
        # The moment when both get equal return the result
        # Helped by perplexity

l = [30,60,180,20,10]
n= len(l)
found = False

for i in range(n):
    for j in range(i+1,n):
        first_part = l[i]*l[j]
        for k in range(n-1,-1,-1):
            if k==i or k==j:   #To avoid the reuse of indices
                continue
            for a in range(k-1,-1,-1):
                if a==i or a==j:
                    continue
                second_part = l[k]*l[a]
                if first_part==second_part:
                    print(first_part)
                    found = True
                    break
            if found:
                break
        if found:
            break
    if found:
        break

