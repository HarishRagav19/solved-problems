'''tank = 100
bucket_size = 20
l = [20,15,10,20,20,20]
wanted_percentage = 80
calculated_percentage = int((wanted_percentage/tank)*100)
if calculated_percentage<wanted_percentage:
    print("Tank not full")
else:
    result = []
    for i in l:
        result.append(i)
        if sum(result)>=wanted_percentage:
            break
        else:
            continue
    print(len(result))'''  #Failed for 4 test cases

#Resolved code
tank = 150
bucket_size = 50
l = [10, 20, 50, 10, 10]
wanted_percentage = 80

required_volume = (wanted_percentage / 100) * tank
current_volume = 0
bucket_count = 0

for i in l:
    current_volume += i
    bucket_count += 1
    if current_volume >= required_volume:
        print(bucket_count)
        break
else:
    print("TANK NOT FULL")

#Input in skill rack
'''l = []
while True:
    try:
        get = int(input())
        if get==-1:
            break
        l.append(get)
    except EOFError:
        break
tank =l[0]
bucket_size=l[1]
values = l[2:]'''



