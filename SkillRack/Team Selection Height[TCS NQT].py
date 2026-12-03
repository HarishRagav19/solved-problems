l =[
    ["Abc", 5.6],
    ["xyyzzz", 5.1],
    ["Ijkk", 5.9],
    ["PPPqr", 6.1],
    ["Raaath", 5.6],
    ["caaarl", 5.7],
    ["maarq", 5.7],
    ["Tood", 5.5]
]

k = 5
length = len(l)

sorted_height = []
for i in range(length):
    sorted_height.append(l[i][1])
sorted_height.sort(reverse=True)
print(sorted_height)

t = sorted_height[:k]
print(t)
result = []
for i in range(length):
    if l[i][1] in t:
        result.append(l[i])
print(result[:k])

'''l = [
    ['abcd', 5.6],
    ['kaakoo', 5.5],
    ['yoogu', 4.9],
    ['meegkka', 4.5],
    ['tikku', 5.5],
    ['sinnsoo', 4.9]
]'''

# Not solved