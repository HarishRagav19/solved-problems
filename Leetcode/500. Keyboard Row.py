a1 = ['q','w','e','r','t','y','u','i','o','p']
a2 = ['a','s','d','f','g','h','j','k','l']
a3 = ['z','x','c','v','b','n','m']

words = ["Hello","Alaska","Dad","Peace"]

result = []
for word in words:
    word = word.lower()

    if all(i in a1 for i in word):
        result.append(1)
    elif all(i in a2 for i in word):
        result.append(1)
    elif all(i in a3 for i in word):
        result.append(1)
    else:
        result.append(0)

print(result)

final = []
for i in range(len(words)):
    if result[i]==1:
        final.append(words[i])
    else:
        continue
print(final)

# Solved on dec 18 2026