'''n = 81
digit_value = 0
og_n = n
for i in range(len(str(n))):
    digit_value += n%10
    n //=10

square_value = digit_value**2
print(square_value)
if og_n==square_value:
    print(True)
else:
    print(square_value)'''


n = 81
sqrt_value = int(n**0.5)
og_n = n
sum = 0
while n > 0:
    temp = n % 10
    sum += temp
    n //= 10
print(sum)
