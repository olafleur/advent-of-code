f = open("day02-puzzle-input.txt", "r")

dist = 0
pattern = 'roygbv'
freq = dict()
rearrange = ''
i = 0

for ligne in f:
    for char in ligne:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

print(freq)


def best(x):
    global rearrange
    c = x
    found = False
    while not found:
        print('search ', c)
        if pattern[c] in freq:
            print('found', c, pattern[c])
            rearrange += pattern[c]
            found = True
            freq[pattern[c]] -= 1
            if freq[pattern[c]] == 0:
                del freq[pattern[c]]
        else:
            c = (c - 1) % 6

    return c


while freq:
    j = best(i)

    if j > i:
        dist += j - i
    elif j == i:
        dist += 6
    else:
        dist += (j + 6 - i)

    i = j
    print(freq)

print(rearrange)
print(dist)
