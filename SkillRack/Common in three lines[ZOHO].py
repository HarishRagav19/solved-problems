a = "I walk everyday in the morning"
b = "I run everyday in the evening"
c = "I swim everyday in the night"
main_list = [a.split(), b.split(), c.split()]
a1 = set(main_list[0])
b1 = set(main_list[1])
c1 = set(main_list[2])

common = list(a1&b1&c1)
ordered = []
for i in main_list[0]:
    if i in common:
        ordered.append(i)
print(*ordered)
print(" ".join(ordered))

#Solved on 18 August 2025
# no AI used