f = open("day01-puzzle-input.txt", "r")

freq = dict()

for ligne in f:
    num = int(ligne)

    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

num1 = max(freq, key=freq.get)

del freq[num1]

num2 = max(freq, key=freq.get)

del freq[num2]

num3 = max(freq, key=freq.get)

print(num1, num2, num3)

print(num1 * num2 * num3)
