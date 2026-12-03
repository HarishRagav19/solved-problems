n = 15
result = []

for i in range(1, n+1):
    if i%3!= 0 and i%5!=0:
        result.append(str(i))
    elif i%3 ==0  and i%5 ==0:
        result.append("Fizzbuzz")
    elif i%3 == 0:
        result.append("Fizz")
    elif i%5 == 0:
        result.append("Buzz")
print(result)