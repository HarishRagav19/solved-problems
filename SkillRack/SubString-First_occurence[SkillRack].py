# DAILY CHALLENGE [19-07-2025]

'''s = "corporate"
key = "oar"
index_list =  set()
for i in s:
    if i in key:
        index_list.add(s.find(i))

result = list(index_list)
print(s[min(result):max(result)+1])'''   #Accepted

'''s = "corporate"
key = "oar"
index_list = []
for i in s:
    if i in key:
        a = s.find(i)
        if a != -1 and a not in index_list:
            index_list.append(a)
print(s[min(index_list):max(index_list)+1])''' #Accepted
