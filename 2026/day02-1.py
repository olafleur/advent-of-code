f = open("day02-puzzle-input.txt", "r")

dist = 0
pattern = 'roygbv'
i = 0

for ligne in f:
    for char in ligne:
        j = pattern.index(char)
        print(char, j, i)
        if j > i:
            dist += j - i
        elif j == i:
            dist += 6
        else:
            dist += (j + 6 - i)
        i = j
        print(dist)

print(dist)
