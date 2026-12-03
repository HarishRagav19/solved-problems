# array = [-100,-98,-1,2,3,4]
# size = len(array)
# for step in range(size):
#     min_idx = step
#     for i in range(step + 1, size):
#         if abs(array[i]) > array[min_idx]:
#             min_idx = i
#     (array[step], array[min_idx]) = (array[min_idx], array[step])
# print(array)
#
# l = array[:3]
# result = 1
# for i in l:
#     result*= i
# print(result)

##################################################
# array = [-1,-2,-3]
# positive = []
# negative = []
#
# for i in array:
#     if i<0:
#         negative.append(i)
#     else:
#         positive.append(i)
#
# positive.sort(reverse=True)
# negative.sort()
#
# a = 1
# if not positive:
#     a = 0
# else:
#     for i in range(3):
#         a*= positive[i]
#
# b = 1
# if not negative:
#     b = 0
# else:
#     b = positive[0]
#     for i in range(2):
#         b*= negative[i]
#
# maximum = 0
# if a>b:
#     maximum=a
# else:
#     maximum=b
#
# print(maximum)

#####################################################3
array = [-100,-98,-1,2,3,4]
positive = []
negative = []

for i in array:
    if i < 0:
        negative.append(i)
    else:
        positive.append(i)

positive.sort(reverse=True)
negative.sort()

a = 1
if len(positive) >= 3:
    for i in range(3):
        a *= positive[i]
else:
    a = float('-inf') # Negative infinity

b = 1
if len(positive) >= 1 and len(negative) >= 2:  # 1 positive × 2 smallest negatives
    b = positive[0] * negative[0] * negative[1]
else:
    b = float('-inf')

c = 1
if len(negative) >= 3:   # all negatives case
    c = negative[-1] * negative[-2] * negative[-3]
else:
    c = float('-inf')

maximum = max(a, b, c)
print(maximum)



