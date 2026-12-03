#Conditions:
    # Exactly should reverse the word in descending order
    # No Duplicates should be printed

s = "cake"  #o/p-> keca
setting = set(s)
result = ""
for i in reversed(sorted(setting)):
    result += i
print(result)   # Accepted Solved on July 19 2025


#Pure Python without any Built-in Functions [Given by Co-pilot]
'''s = "cake"
# Step 1: Remove duplicates manually
unique_chars = []
for char in s:
    found = False
    for u in unique_chars:
        if char == u:
            found = True
            break
    if not found:
        unique_chars.append(char)

# Step 2: Sort manually using basic selection sort
for i in range(len(unique_chars)):
    min_idx = i
    for j in range(i + 1, len(unique_chars)):
        if unique_chars[j] < unique_chars[min_idx]:
            min_idx = j
    # Swap
    unique_chars[i], unique_chars[min_idx] = unique_chars[min_idx], unique_chars[i]

# Step 3: Reverse manually
result = ""
for i in range(len(unique_chars) - 1, -1, -1):
    result += unique_chars[i]

print(result)  # Output: keca'''



# Manual Benchmarking using Co-pilot

#Execution Time
    #Your Code	0.000012 seconds
    #Manual Code	0.000045 seconds

#Memory Used
    #Your Code	0.27 KB
    #Manual Code	0.41 KB