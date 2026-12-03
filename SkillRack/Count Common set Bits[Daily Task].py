# n = 4
# og_l = [11,75,57,59]
# og_bin = [bin(i)[2:] for i in og_l]
# print(og_bin)
#
# count = 0
# count_l = []
# for i in range(n):
#     for j in range(n-1, -1, -1):
#         if og_bin[i][j]=='1':
#             count+=1
#         else:
#             continue
#     count_l.append(count)
# print(count)
# print(count_l)

# n = 4
# og_l = [75, 57, 59, 11]

n = 5
og_l = [486, 495, 299, 431, 511]
og_bin = [bin(i)[2:] for i in og_l]

max_len = max(len(b) for b in og_bin)
og_bin = [b.zfill(max_len) for b in og_bin]#GPT

count = 0
for i in range(max_len):
    bit_set = True
    for j in range(n):
        if og_bin[j][i] != '1':
            bit_set = False
            break
    if bit_set:
        count += 1

print("Common Set Bits:", count)
