s =  "a2bc78xyz105" #"lion1234cat523"
alpha = ""
digits = ""

for i in s:
    if i.isalpha():
        alpha+=i
    if i.isdigit():
        digits+=i
    else:
        continue

result = ""
for i in range(len(alpha)):
    result += alpha[i]* int(digits[i])
print(result)

