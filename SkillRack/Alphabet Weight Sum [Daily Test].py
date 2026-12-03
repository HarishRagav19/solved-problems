'''s = 'Skillrack'
s1 = s.lower()
words = []
for i in range(97,123):
    words.append(chr(i))

terms = 26
a = 0
b = 1
values = []
for i in range(terms):
    values.append(a)
    temp = a + b
    a = b
    b = temp

temp2 = []
for i in range(len(values)):
    temp2.append([words[i], values[i]])


dictionary = dict(temp2)

result = 0
for i in s1:
    result += dictionary[i]
print(result)'''

s = 'Skillrack'
s1 = s.lower()
words = []
for i in range(97,123):
    words.append(chr(i))

terms = 26
a = 0
b = 1
values = []
for i in range(terms):
    values.append(a)
    temp = a + b
    a = b
    b = temp

dictionary = {}
for i in range(26):
    dictionary[words[i]] = values[i]

result = 0
for i in s1:
    result += dictionary[i]
print(result)