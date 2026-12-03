n = 10

if n == 1 or n == 0:
    print(0)
else:
    result = []
    for i in range(n - 1, 1, -1):
        is_prime = True
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            result.append(i)

    print(result)
    print(len(result))

# Not Solved
