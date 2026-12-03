# 1st Day-> c+k
# 2nd Day-> Password of day[1] of the employee + c + 1

# n = 10
# code = 500
# days = 3
#
# day_1 = []
# for i in range(1, n+1):
#     day_1.append(code+i)
#
# l = []
# i = 2
# while i <= days:
#     temp_day = []
#     for k in range(n):
#         temp = day_1[k] + code + (i - 1)
#         temp_day.append(temp)
#     l.append(temp_day)
#     i += 1
#
# print(day_1)
# for i in range(len(l)):
#     print(l[i])

n = 7
code = 120
days = 6

day_1 = []
for i in range(1, n + 1):
    day_1.append(code + i)


all_days = [day_1]


for i in range(2, days + 1):
    current_day = []
    for k in range(n):
        temp = all_days[i - 2][k] + code + (i-1)
        current_day.append(temp)
    all_days.append(current_day)


for d in range(days):
    print(*all_days[d])
