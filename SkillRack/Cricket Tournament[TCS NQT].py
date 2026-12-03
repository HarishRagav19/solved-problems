l = ['chennai','Delhi', 'Mumbai','Kolkata']
result = []
for i in range(len(l)):
    for j in l[i+1:]:
        result.append(f"{l[i]} vs {j}")
total = len(result)
print("Total Matches:",total)
for i in result:
    print(i)