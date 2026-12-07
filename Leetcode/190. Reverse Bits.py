# n = 43261596
# n_bit = bin(n)[2:].zfill(32)
# print("The bit value of the input->", n_bit)
#
# n_bit_reversed = n_bit[::-1]
# print("The value of the reversed bit->",n_bit_reversed)
#
# final = int(n_bit_reversed,2)
# print("The final output is->",final)  #Solved -> 7 Dec 2026
#-------------------------------------------------------------------------------------------------------

n = 43261596

#Converting to binary
binary = ""
while n > 0:
    remainder = n % 2
    binary += str(remainder)
    n = n // 2
print("The unmodified binary is->",binary)

#reversing the number to get the input's binary number
binary_number = ""
for i in binary:
    binary_number = i+binary_number
print("The Binary number is->",binary_number)

#checking and adding zeros to match the 32 bit length to solve the problem
if len(binary_number)==32:
    l = []
    for i in range(len(binary)):
        if binary[i] == "0":
            continue
        if binary[i] == "1":
            l.append(2 ** i)
    print("The integer value is->",sum(l))
else:
    digits_missed = 32-len(binary_number)
    binary_number = ("0"*digits_missed)+binary_number
    l = []
    for i in range(len(binary)):
        if binary[i] == "0":
            continue
        if binary[i] == "1":
            l.append(2 ** i)
    print("The integer value is->",sum(l))

#---------------------------------------------------------------------------------------
n = 43261596
#Converting to binary
binary = ""
while n > 0:
    remainder = n % 2
    binary += str(remainder)
    n = n // 2
print("The unmodified binary is->",binary)

digits_missed = 32 - len(binary)
binary_number = binary + ("0" * digits_missed)
print("The binary number is->",binary_number)

print(int(binary_number,2))
#-----------------------------------------------------------------------------------------






