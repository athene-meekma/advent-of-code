import math

#fn = 'example.txt'
fn = 'input.txt'

grid = []
with open(fn, 'r') as f:
    for line in f:
        grid.append(line.strip())

def isTree(i, j):
    if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[i]):
        return False
    return grid[i][j] == '#'

cornered = 0
size = len(grid)

for row in range(size):
    for col in range(len(grid[row])):
        if isTree(row, col):
            for step in range(1, size):
                right = col + step
                down = row + step

                for tilt in range(0, size):
                    rightPoint = (row + tilt, right)
                    downPoint = (down, col - tilt)
                    diagPoint = (down + tilt, right - tilt)

                    if isTree(*diagPoint) and isTree(*downPoint) and isTree(*rightPoint):
                        #print('Right point', rightPoint)
                        #print('Down point', downPoint)
                        #print('Diag point', diagPoint)
                        #print()
                        cornered += 1

print(cornered)