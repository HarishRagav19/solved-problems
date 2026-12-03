# Directly Don't use inbuilt functions

#CODE 1:
'''a = "0"
b = "0"

d = {'0':0,'1':1, '2':2, '3':3, '4':4, '5':5,'6':6,'7':7,'8':8,'9':9}

a1 = list(a)
a2 = list(b)

result1 = []
result2 = []

n1 = 0
n2 = 0
for i in a1:
    result1.append(d[i])


for j in result1:
    n1 = n1*10+j

for i in a2:
    result2.append(d[i])


for j in result2:
    n2 = n2*10+j

final_result= n1+n2
f = f"{final_result}"
print(f"{final_result}")
print(final_result)
print(type(f))'''

#CODE 2:
a = "11"
b = "123"


d = {'0':0,'1':1, '2':2, '3':3, '4':4, '5':5,'6':6,'7':7,'8':8,'9':9}

a1 = list(a)
a2 = list(b)

result1 = []
result2 = []

n1 = 0
n2 = 0
for i in a1:
    result1.append(d[i])


for j in result1:
    n1 = n1*10+j

for i in a2:
    result2.append(d[i])


for j in result2:
    n2 = n2*10+j


final_result= n1+n2
f = final_result
if final_result == 0:
    f = 0
    print("0")
else:
    r = ''
    while f>0:
        temp = f % 10
        if temp == 0:
            r += '0'
        elif temp == 1:
            r += '1'
        elif temp == 2:
            r += '2'
        elif temp == 3:
            r += '3'
        elif temp == 4:
            r += '4'
        elif temp == 5:
            r += '5'
        elif temp == 6:
            r += '6'
        elif temp == 7:
            r += '7'
        elif temp == 8:
            r += '8'
        elif temp == 9:
            r += '9'
        f//=10
    print(r[::-1])

#CODE 3:
'''def int_to_string(n):
    if n == 0:
        return '0'
    result = ''
    is_negative = n < 0
    n = abs(n)
    while n > 0:
        digit = n % 10
        result = chr(ord('0') + digit) + result
        n //= 10
    if is_negative:
        result = '-' + result
    return result


class Solution:
    def addStrings(self, a: str, b: str) -> str:
        d = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
             '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}

        a1 = list(a)
        a2 = list(b)

        result1 = []
        result2 = []

        n1 = 0
        n2 = 0

        for i in a1:
            result1.append(d[i])

        for j in result1:
            n1 = n1 * 10 + j

        for i in a2:
            result2.append(d[i])

        for j in result2:
            n2 = n2 * 10 + j

        final_result = n1 + n2
        return int_to_string(final_result)'''