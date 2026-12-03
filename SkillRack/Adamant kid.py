n = "crayon"
x = 3
y = 21
repetition = y//2

multiplied_word = n*repetition
a = multiplied_word[x-1]
b = multiplied_word[y-1]
print(a,b)
if a == b:
    print("YES")
else:
    print("NO")