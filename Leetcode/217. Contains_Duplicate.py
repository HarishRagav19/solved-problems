'''a = [3,1]
b = set(a)
if a==list(b):
    print(False)
else:
    print(True)'''  #Gives error because the set makes the list unordered

a = [3, 1]
b = list(dict.fromkeys(a))  # Removes duplicates and preserves order
if a == b:
    print(False)
else:
    print(True)

#Solved on July 12 2025