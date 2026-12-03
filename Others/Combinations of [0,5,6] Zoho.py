n = 1000
length = 0
temp = n
while temp > 0:
    temp //= 10
    length += 1
print("Length of n=",length)

s = "056"
l = []

if length==2:
    for i in range(len(s)):
        l.append(int(s[i]))
elif length==3:
    for i in range(len(s)):
        for j in range(len(s)):
            if i != j and j != i or i==j or j==i:
                l.append(int(s[i] + s[j]))

elif length==4:
    for i in range(len(s)):
        for j in range(len(s)):
            for k in range(len(s)):
                if i != j and j != k and i != k or  i==j or i==k or j==k:
                    l.append(int(s[i] + s[j] + s[k]))
l.sort()
print("Values=",l)
print("count=",len(l))

# n = 100
# result = []
# for i in range(n):
#     if i%10 ==0 or i%10 == 5 or i%10== 6:
#         if (i%100)//10 == 0 or (i%100)//10 == 5 or (i%100)//10 == 6:
#             result.append(i)
# print(result)
# print(len(result))

# n = 10
# result = []
# for i in range(n):
#     if i%10 ==0 or i%10 == 5 or i%10== 6:
#             result.append(i)
# print(result)
# print(len(result))

# n = 1000
# result = []
# for i in range(n):
#     if i%10 ==0 or i%10 == 5 or i%10== 6:
#         if (i%100)//10 == 0 or (i%100)//10 == 5 or (i%100)//10 == 6:
#             if (i%1000)//100 == 0 or (i%1000)//100 == 5 or (i%1000)//100 == 6:
#                 result.append(i)
# print(result)
# print(len(result))

'''n = 1000

length = 0
temp = n
while temp > 0:
    temp //= 10
    length += 1
print("Length of n=", length)

i_values = []
power = 10
while power <= n:
    i_values.append(power)
    power *= 10
print("Iteration_values=", i_values)

result = []
for i in range(n):
    if i % i_values[0] == 0 or i % i_values[0] == 5 or i % i_values[0] == 6:
        if i % i_values[1]//i_values[0] == 0 or i % i_values[1]//i_values[0] == 5 or i % i_values[1]//i_values[0] == 6:
            if i % i_values[2]//i_values[1] == 0 or i % i_values[2]//i_values[1] == 5 or i % i_values[2]//i_values[1] == 6:
                result.append(i)


print("Values=", result)
print("Count=", len(result))'''






