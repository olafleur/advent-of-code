import matplotlib.pyplot as plt

f = open("day09-puzzle-input.txt", "r")

pts = []
maximum = 0
max_pt = []

for ligne in f:
    coord = ligne.replace('\n', '').split(',')
    pts.append((int(coord[0]), int(coord[1])))
    
for i in range(len(pts) - 1):
    plt.plot([pts[i][0], pts[i+1][0]], [pts[i][1], pts[i+1][1]])

plt.show()
