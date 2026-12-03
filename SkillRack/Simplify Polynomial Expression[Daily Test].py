#s = '-4x^1+3x^2-7x^0+9x^1-12x^2-5x^4'
s = '+105x^3+5x^5+99x^4-105x^3+5x^5-10x^5'
#s = '+1x^1-2x^50-1x^1+2x^50'

index_of_plus_minus = []
for i in range(len(s)):
    if s[i]=='-' or s[i]=='+':
        index_of_plus_minus.append(i)
print(index_of_plus_minus)

values = []
for i in range(len(index_of_plus_minus)-1):
    values.append(s[index_of_plus_minus[i]:index_of_plus_minus[i+1]])
values.append(s[index_of_plus_minus[-1]:])
print(values)

exponential_power = []
unique_exponential = []
x_values = []
tem2 = ''
for i in range(len(values)):
    temp = values[i]
    for j in range(len(temp)):
        if temp[j] == 'x':
            if temp[j + 1] == '^':
                tem = temp[j + 2:]
                tem2 = temp[:j]
                x_values.append([tem2, tem])
                exponential_power.append(tem)
                if tem not in unique_exponential:
                    unique_exponential.append(tem)

combined_terms = {}
for i in x_values:
    coeff = int(i[0])
    exp = int(i[1])
    if exp in combined_terms:
        combined_terms[exp] += coeff
    else:
        combined_terms[exp] = coeff
print(combined_terms)

final_terms = []
for exp in sorted(combined_terms.keys(), reverse=True):
    coeff = combined_terms[exp]
    if coeff == 0:
        continue
    if coeff > 0:
        if final_terms:
            final_terms.append(f'+{coeff}x^{exp}')
        else:
            final_terms.append(f'+{coeff}x^{exp}')
    else:
        final_terms.append(f'{coeff}x^{exp}')

if not final_terms:
    print(0)
else:
    print("".join(final_terms))
