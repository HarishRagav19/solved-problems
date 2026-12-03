# Get a sentence as input
# Get the index of the word
# If the length of that word is odd split into halves with the middle element merging with both the elements
# If the length of that word is even then equally split and merge it.

#My Code:
get = "This is the right choice"
k = 4
l = get.split()

reversing_word = l[k-1]
length = len(reversing_word)

if length % 2 == 1:   #odd case
    mid = length // 2
    first_half = reversing_word[:mid+1]
    second_half = reversing_word[mid:]
    result = second_half + first_half[::-1]
    remove = l.pop(k-1)
    insert = l.insert(k-1, result)
    print(*l)
elif length % 2 == 0: #even case
    mid = length // 2
    first_half = reversing_word[:mid]
    second_half = reversing_word[mid:]
    result =  second_half+first_half[::-1]
    remove = l.pop(k - 1)
    insert = l.insert(k - 1, result)
    print(*l)

# Solved on 8 July 2025