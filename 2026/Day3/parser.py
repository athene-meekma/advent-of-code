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

                # Right down
                if isTree(down, right) and isTree(down, col) and isTree(row, right):
                    print('Tree right down!', (row, col))
                    cornered += 1

print(cornered)