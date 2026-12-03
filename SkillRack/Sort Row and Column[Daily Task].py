matrix = [
            [96, 66, 74, 60, 18],
            [42, 12, 96, 62, 15],
            [68, 29, 64, 92, 24],
            [60, 44, 37, 61, 53],
]

rows = len(matrix)
cols = len(matrix[0])

rows_sorted = []
for i in range(rows):
    rows_sorted.append(sorted(matrix[i]))

for i in range(rows):
    for j in range(cols):
        print(rows_sorted[i][j], end =" ")
    print()

cols_sorted = []

for j in range(cols):
    column = []
    for i in range(rows):
        column.append(rows_sorted[i][j])
    cols_sorted.append(sorted(column))

print("\nFinal Result:\n")

for i in range(rows):
    for j in range(cols):
        print(cols_sorted[j][i], end=" ")
    print()
