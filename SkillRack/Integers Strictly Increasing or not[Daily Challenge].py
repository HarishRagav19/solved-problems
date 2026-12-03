l = ["5B", "2a", "15x", "11w"]

items = []
for s in l:
    num = int(''.join(ch for ch in s if ch.isdigit()))
    alpha = ''.join(ch for ch in s if ch.isalpha()).lower()
    items.append((alpha, num))

items.sort()

is_valid = all(items[i][1] <= items[i+1][1] for i in range(len(items)-1))

sorted_list = [f"{num}{alpha}" for alpha, num in items]
print("Sorted list:", sorted_list)
print("Yes" if is_valid else "No")

#Solved on 17 August 2025
#Logic was right but used copilot for more cleaner code and condition checking