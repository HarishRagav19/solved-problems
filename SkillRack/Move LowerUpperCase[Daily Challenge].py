def move_LowerUpperCase(n):
    lower = ""
    upper = ""
    digits = ""
    for i in s:
        if i.islower():
            lower += i
        elif i.isupper():
            upper += i
        elif i.isdigit():
            digits += i
    result = lower+digits+upper
    return result

s = '50ranGesAretheRe'
print(move_LowerUpperCase(s))
