s = "amapodumadam"
a = "a"
b = "m"

count = 0
for i in range(len(s) - 1):
    if s[i] == a and s[i+1] == b:
        count += 1

print(count)

#solved on July 13 2025