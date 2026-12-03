n = 8
train = ['AB','DK','GH','KJ','OP','RS','XY','TK']
distance = [600,800,750,900,1600,900,1400,1500]
source, destination = 'RS','XY'
og_fare = 10

source_index = train.index(source)
destination_index = train.index(destination)
stations = []
i = source_index
total = []
while True:
    stations.append(train[i])
    i = (i + 1) % len(train)
    total.append(i)
    if train[i] == destination:
        stations.append(train[i])
        break

'''total_distance = []
for i in stations:
    if i in train:
        total_distance.append(train.index(i))
print(total_distance)'''
result = []
for i in total:
    result.append(distance[i])

total_distance = 0
for i in result:
    total_distance+=i
print(total_distance)

fare = total_distance/1000
final_fare = fare*og_fare
print(int(-(-final_fare//1)))
