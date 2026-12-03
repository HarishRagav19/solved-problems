s = "Aei ouaE IOU"
vowels = ['a','e','i','o','u','A','E','I','O','U']
for_counting = []
non_vowels = []

for i in s:
    if i in vowels:
        for_counting.append(i.lower())
    else:
        non_vowels.append(i)

print(f"a:{for_counting.count('a')}")
print(f"e:{for_counting.count('e')}")
print(f"i:{for_counting.count('i')}")
print(f"o:{for_counting.count('o')}")
print(f"u:{for_counting.count('u')}")

result = "".join(non_vowels).strip()

if not result:
    print("-1")
else:
    print(" ".join(result.split()))

# The most Gaandu problem ever solved
# Solved on 18 August 2025