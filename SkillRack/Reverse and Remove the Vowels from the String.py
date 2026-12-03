n = "environment"
vowels = "aeiou"
positions = []
words = list(n)
for i, ch in enumerate(n):
    if ch in vowels:
        positions.append(i+1)

print(positions)
reversed_word = words[::-1]
result = []

for j in sorted(positions, reverse=True):
    result.append(reversed_word.pop(j-1))
print(result)

Final_result = "".join(reversed_word)
print(Final_result)

# Solved on 11 August 2025