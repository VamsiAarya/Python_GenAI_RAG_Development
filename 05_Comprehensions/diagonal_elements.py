matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

diags = [ matrix[ind][ind] for ind in range(len(matrix))]

print(diags)