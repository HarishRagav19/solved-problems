s = "Bot7tle98"
char = []
indices = []

for i in range(len(s)):
    if s[i].isdigit():
        indices.append([i, s[i]])
    elif s[i].isalpha():
        char.append(s[i])

char.reverse()
print(indices)
for i in range(len(indices)):
    char.insert(indices[i][0], indices[i][1])

print("".join(char))
