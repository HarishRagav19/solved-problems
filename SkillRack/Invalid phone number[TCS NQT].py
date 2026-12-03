'''l = []
while True:
    get = input()
    if get == 'q' or get == 'Q':
        break
    else:
        l.append(get)
print(l)'''

l = [
    "9854653221",
    "997878A1576",
    "9992224578",
    "999225789900",
    "986578989B",
    "817524990",
    "Q."
]
length = len(l)-1
count1 = 0
for i in range(length):
    if l[i].isdigit() and len(l[i])==10:
        count1+=1
print(length-count1)

# Solved on 18 August 2025
# No AI Tools