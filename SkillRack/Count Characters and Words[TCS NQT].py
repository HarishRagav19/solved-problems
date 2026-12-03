s = "hello I am Rishav and I am coding in python"
'''l = s.split()
print(len(s))
print(len(l))'''

'''letter = 0
for i in s:
    letter+=1
print(letter)

word = 1
for i in range(len(s)):
    if s[i]==" ":
        word+=1
print(word)'''

letter = 0
word = 1

for i in range(len(s)):
    letter += 1
    if s[i] ==" ":
        word+=1
print(letter,word)