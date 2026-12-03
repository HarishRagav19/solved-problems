l = [
    ["111", "1", "11111111111111"],
    ["1111111111111111111111111", "111111111111111", "111111111111111111111"],
    ["11111111", "11111", "1", "111111111111111111"],
    ["1111111111111", "11111"]
]

words = []
for i in range(97,123):
    words.append(chr(i))

lengths = []
for i in l:
    lengths.append(len(i))
print(lengths)

temp = ''
indices = []
for i in range(len(l)):
    for j in range(len(l[i])):
        temp = l[i][j]
        indices.append(len(temp))


found_words = []
for i in indices:
    found_words.append(words[i-1])
print(found_words)

result = []
index = 0

for l in lengths:
    word = ''
    for i in range(l):
        word += found_words[index]
        index += 1
    result.append(word)

print(*result)


'''
l = []
while True:
    try:
        raw = input().strip()
        if raw == '-1':
            break
        sub = [i.strip() for i in raw.split()]
        l.append(sub)
    except EOFError:
        break
print(l)'''

