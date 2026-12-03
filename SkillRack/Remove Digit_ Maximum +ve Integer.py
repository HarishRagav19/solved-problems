'''n = 15958
n1 = n
length = 0
temp = n
while temp > 0:
    temp //= 10
    length += 1

num = []
for i in range(length):
    temp = n1%10
    num.append(temp)
    n1//=10

num.reverse()
print(num)

index_of_five = []
for i in range(length):
    if num[i] == 5:
        index_of_five.append(i)
print(index_of_five)
####################################

num.pop(index_of_five[0])
r = 0
for i in range(len(num)):
    r = r*10+num[i]
print(r)'''

#procedure
'''Question: remove digit and return maximum +ve integer
1. find the length of the number
2. append each digit in a list
3. reverse it
4. find the occurence index of the digit 5 and keep it in a list
5. pop the first index where 5 is there and join the remaining number 
 5.1 Like wise do it should dynamically remove the others and append the result

6. if input is 15958 in list there should be 1598 and 1958 output is 1958
    if input is -500 then output is 0
        if input is -5953 then output is -595'''


n = -5953

n1 = abs(n)
length = 0
temp = n1
while temp > 0:
    temp //= 10
    length += 1

num = []
temp = n1
for i in range(length):
    digit = temp % 10
    num.append(digit)
    temp //= 10


num.reverse()
print("Digits:", num)


index_of_five = []
for i in range(length):
    if num[i] == 5:
        index_of_five.append(i)
print("Indices of 5:", index_of_five)


results = []
for idx in index_of_five:
    temp_list = num.copy()
    temp_list.pop(idx)
    r = 0
    for d in temp_list:
        r = r * 10 + d
    results.append(r)

print("Possible results:", results)


if n >= 0:
    ans = max(results) if results else 0
else:
    ans = -min(results) if results else n

print("Answer:", ans)


