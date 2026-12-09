f = open("day03-puzzle-input.txt", "r")

grid = []
count = 0
max_value = 0

for txt_ligne in f:
    ligne = []
    for c in txt_ligne:
        if c != '\n':
            ligne.append(c)
    grid.append(ligne)

print(grid)
max_value = len(grid) - 1

potential_top = []

for i in range(len(grid)-1):
    potential_top = []
    for j in range(len(grid[i])):
        if grid[i][j] == '#':
            potential_top.append(j)
    for x in range(len(potential_top)-1):
        for y in range(x + 1, len(potential_top)):
            print(potential_top[x], potential_top[y])
            diff = potential_top[y] - potential_top[x]

            print(i + diff, potential_top[x])
            print(i + diff, potential_top[y])
            if i + diff <= max_value and potential_top[x] <= max_value and potential_top[y] <= max_value and grid[i + diff][potential_top[x]] == '#' and grid[i + diff][potential_top[y]] == '#':
                print('FOUND', (i, potential_top[x]), (i, potential_top[y]), (i + diff, potential_top[x]), (i + diff, potential_top[y]))
                count += 1

print(count)
