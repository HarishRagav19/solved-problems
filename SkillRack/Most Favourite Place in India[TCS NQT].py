dictionary = {1:'Jaipur', 2 :'Agra', 3:'Rishikesh', 4:'Goa', 5:'Mysore'}
l = [4,3,2,4,1,3,4,1,3] #[1,4,5,2,2,3,5,2,3,2,2,1,1]

count = []
for i in range(1, 6):
    count.append([i, l.count(i)])

maxi = 0
max_index = []
for i in range(len(count)):
    temp = count[i][1]
    maxi = max(maxi,temp)

for i in range(len(count)):
    if count[i][1] == maxi:
        max_index.append(count[i][0])

result = []
for i in max_index:
    result.append(dictionary[i])

for i in result:
    print(i)

